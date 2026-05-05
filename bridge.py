#!/usr/bin/env python3
"""Conqueror Bridge - FastAPI proxy untuk OpenRouter API dengan manajemen API key otomatis.

Melakukan load balancing dan tracking penggunaan API key harian terhadap
OpenRouter AI API, mendukung model tencent/hy3-preview:free.
"""

import json
import logging
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
import httpx
import uvicorn

# ── Configuration ───────────────────────────────────────────────────────────────

LOG_FILE: Path = Path.home() / ".conqueror_bridge.log"
TRACKER_FILE: Path = Path.home() / ".cbridge_tracker.json"
OPENROUTER_URL: str = "https://openrouter.ai/api/v1/messages"
PORT: int = int(os.environ.get("PORT", "8082"))
MODEL: str = os.environ.get("MODEL", "tencent/hy3-preview:free")
DAILY_LIMIT: int = int(os.environ.get("DAILY_LIMIT", "200"))

# Load API keys from environment variable (comma-separated)
_raw_keys: str = os.environ.get("OPENROUTER_API_KEYS", "")
API_KEYS: list[str] = [k.strip() for k in _raw_keys.split(",") if k.strip()]

# ── Logging ────────────────────────────────────────────────────────────────────

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.FileHandler(LOG_FILE), logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger("ConquerorBridge")

# ── Tracker Functions ───────────────────────────────────────────────────────────


def _today() -> str:
    """Return current date string in YYYY-MM-DD format."""
    return datetime.now().strftime("%Y-%m-%d")


def load_tracker() -> dict:
    """Load tracker data from disk, resetting if date has changed.

    Returns:
        dict: Tracker data dengan struktur {"date": str, "keys": {short_key: {"count": int, "full": str}}}
    """
    today: str = _today()

    if TRACKER_FILE.exists():
        try:
            data: dict = json.loads(TRACKER_FILE.read_text())
            if data.get("date") == today:
                return data
        except (json.JSONDecodeError, IOError):
            logger.warning("Tracker file corrupted, reinitializing")

    data = {"date": today, "keys": {}}
    for key in API_KEYS:
        data["keys"][key[:15] + "..."] = {"count": 0, "full": key}
    save_tracker(data)
    return data


def save_tracker(data: dict) -> None:
    """Save tracker data to disk.

    Args:
        data: Tracker data to persist.
    """
    try:
        TRACKER_FILE.write_text(json.dumps(data, indent=2))
    except IOError as e:
        logger.error(f"Failed to save tracker: {e}")


def pick_key() -> Optional[str]:
    """Pilih API key dengan usage terendah yang belum mencapai daily limit.

    Returns:
        str | None: API key terpilih, atau None jika semua key exhausted.
    """
    tracker: dict = load_tracker()
    available: list[tuple[int, str, str]] = [
        (d["count"], d["full"], short)
        for short, d in tracker["keys"].items()
        if d["count"] < DAILY_LIMIT
    ]

    if not available:
        logger.warning("All API keys exhausted for today")
        return None

    available.sort(key=lambda x: x[0])
    _, key, short = available[0]

    tracker["keys"][short]["count"] += 1
    save_tracker(tracker)
    logger.info(f"Using key {short} (count: {tracker['keys'][short]['count']})")
    return key


# ── FastAPI App ─────────────────────────────────────────────────────────────────

app: FastAPI = FastAPI(title="Conqueror Bridge v10.0")


@app.get("/")
async def health() -> dict:
    """Health check endpoint - menampilkan status bridge dan API key."""
    tracker: dict = load_tracker()
    active: int = sum(1 for d in tracker["keys"].values() if d["count"] < DAILY_LIMIT)
    return {
        "status": "CONQUEROR BRIDGE v10.0",
        "model": MODEL,
        "keys_active": active,
        "keys_total": len(API_KEYS),
    }


@app.head("/")
async def head_health() -> Response:
    """HEAD endpoint untuk health check."""
    return Response(status_code=200)


@app.post("/v1/messages")
async def proxy_messages(request: Request) -> Response:
    """Proxy request ke OpenRouter API dengan API key rotation.

    Args:
        request: Incoming HTTP request dari Claude Code.

    Returns:
        Response: Forwarded response dari OpenRouter API.
    """
    api_key: Optional[str] = pick_key()
    if not api_key:
        return JSONResponse({"error": "All API keys exhausted"}, status_code=429)

    try:
        body: dict = await request.json()
    except json.JSONDecodeError:
        return JSONResponse({"error": "Invalid JSON body"}, status_code=400)

    body["model"] = MODEL

    headers: dict[str, str] = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://conqueror-bridge.local",
        "X-Title": "Conqueror Bridge v10.0",
    }

    try:
        async with httpx.AsyncClient(timeout=300) as client:
            resp = await client.post(OPENROUTER_URL, headers=headers, json=body)
        return Response(
            content=resp.content,
            status_code=resp.status_code,
            media_type="application/json",
        )
    except httpx.TimeoutException:
        logger.error("Request to OpenRouter timed out")
        return JSONResponse({"error": "Upstream timeout"}, status_code=504)
    except httpx.ConnectError:
        logger.error("Failed to connect to OpenRouter")
        return JSONResponse({"error": "Upstream unreachable"}, status_code=502)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return JSONResponse({"error": "Internal server error"}, status_code=500)


@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "HEAD", "OPTIONS"])
async def catch_all(request: Request, path: str) -> Response:
    """Catch-all route untuk path yang mengandung 'messages' atau 'v1'.

    Args:
        request: Incoming HTTP request.
        path: Request path.

    Returns:
        Response: Hasil proxy atau 404 error.
    """
    if "messages" in path or "v1" in path:
        return await proxy_messages(request)
    return JSONResponse({"error": "Not found"}, status_code=404)


# ── Entry Point ─────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    if not API_KEYS:
        logger.error("No API keys found! Set OPENROUTER_API_KEYS environment variable.")
        sys.exit(1)

    logger.info(f"Starting Conqueror Bridge v10.0 on port {PORT}")
    logger.info(f"Model: {MODEL}, Keys loaded: {len(API_KEYS)}")
    uvicorn.run(app, host="0.0.0.0", port=PORT, log_level="info")
