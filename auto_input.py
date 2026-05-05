#!/usr/bin/env python3
"""Contoh penggunaan RTK (Rozhak Toolkit) untuk otomatisasi desktop.

Mendemonstrasikan perintah RTK: browse, type, click, key.
"""

import subprocess
import time
from typing import Optional


def rtk(*args: str) -> Optional[str]:
    """Eksekusi perintah RTK.

    Args:
        *args: Argumen perintah RTK (e.g., "click", "300", "300").

    Returns:
        str | None: Output stdout jika berhasil, None jika gagal.
    """
    try:
        result = subprocess.run(
            ["rtk", *args],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if result.returncode != 0:
            print(f"RTK error: {result.stderr.strip()}")
            return None
        return result.stdout.strip()
    except subprocess.TimeoutExpired:
        print(f"RTK timeout: rtk {' '.join(args)}")
    except FileNotFoundError:
        print("RTK tidak ditemukan. Pastikan RTK terinstall dan ada di PATH.")
    return None


def main() -> None:
    """Eksekusi alur otomatisasi desktop menggunakan RTK."""
    print("5 detik tersisa untuk persiapan...")
    for i in range(5, 0, -1):
        print(f"{i}...")
        time.sleep(1)

    print("Membuka Notepad...")
    rtk("edit", "notepad")
    time.sleep(2)

    print("Mengetik teks di Notepad...")
    rtk("type", "CONQUEROR COMPUTER USE - ACTIVE")

    print("Mengklik koordinat (300, 300)...")
    rtk("click", "300", "300")

    print("Membuka GitHub di browser...")
    rtk("browse", "https://github.com")

    print("Semua tugas selesai!")


if __name__ == "__main__":
    main()
