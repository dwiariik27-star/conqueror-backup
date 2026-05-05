# Conqueror Bridge v10.0

> FastAPI proxy untuk OpenRouter API dengan manajemen API key otomatis dan load balancing.

---

## Commands

| Command | Description |
|---------|-------------|
| `cd conqueror_bridge && python bridge.py` | Jalankan bridge server (port 8082) |
| `export OPENROUTER_API_KEYS=sk-... && python bridge.py` | Jalankan dengan API keys dari env |
| `curl localhost:8082/` | Health check |

---

## Architecture

```
conqueror_bridge/
  bridge.py          # FastAPI app - proxy ke OpenRouter API
  auto_input.py      # Demo otomatisasi desktop dengan RTK
  .env.example       # Template environment variables
  .gitignore         # Git ignore rules
  .mcp.json          # MCP server configuration
  .claude/            # Claude Code configuration
    settings.json    # Team-shared permissions & hooks
    CLAUDE.md        # Conqueror system rules (RTK, git, coding)
    agents/          # Custom agent definitions
    commands/        # Custom slash commands
    skills/          # Custom skills
    hooks/           # Pre/post tool use hooks
  memory/            # Persistent project memory
    MEMORY.md        # Index of memory files
    project_ai_workflow.md
    feedback_communication.md
    user_profile.md
  venv/              # Python virtual environment
```

---

## Key Files

| File | Purpose |
|------|---------|
| `bridge.py` | Main FastAPI application - proxy requests ke OpenRouter |
| `CLAUDE.md` | This file — project context untuk Claude |
| `.claude/CLAUDE.md` | System rules: RTK toolkit, coding standards, git rules |
| `.mcp.json` | MCP server definitions (team-shared) |
| `.env.example` | Template untuk environment variables |

---

## Code Style

- **Language**: Python 3.12
- **Framework**: FastAPI + Uvicorn
- **Formatter**: Black (recommended)
- **Type hints**: Wajib untuk semua function signatures
- **Docstrings**: Wajib untuk module, classes, dan functions
- **Naming**: `snake_case` untuk functions/variables, `PascalCase` untuk classes
- **Imports**: Stdlib → third-party → local, alphabetical within groups

---

## Environment Variables

Required variables (copy `.env.example` → `.env`):

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENROUTER_API_KEYS` | Comma-separated API keys untuk rotation | *(required)* |
| `PORT` | Port untuk bridge server | `8082` |
| `MODEL` | Model AI yang digunakan | `tencent/hy3-preview:free` |
| `DAILY_LIMIT` | Limit penggunaan per key per hari | `200` |

---

## API Endpoints

| Endpoint | Method | Description |
|----------|---------|-------------|
| `/` | GET | Health check - status, model, key stats |
| `/` | HEAD | Health check (header only) |
| `/v1/messages` | POST | Proxy ke OpenRouter API |
| `/{path}` | ANY | Catch-all - proxied jika path mengandung "messages" atau "v1" |

---

## Gotchas

- API keys harus di-set via `OPENROUTER_API_KEYS` env var (bukan hardcoded)
- Tracker file (`~/.cbridge_tracker.json`) reset otomatis setiap hari
- Model default: `tencent/hy3-preview:free` (OpenRouter free tier)
- Timeout ke OpenRouter: 300 detik

---

## Resources

- [OpenRouter API Docs](https://openrouter.ai/docs)
- [FastAPI Docs](https://fastapi.tiangolo.com)
- RTK (Rozhak Toolkit) v0.38.0 — toolkit untuk desktop automation
