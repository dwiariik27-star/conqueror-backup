# CONQUEROR FULL STACK v10.0

## System Info
- Nama sistem: CONQUEROR FULL STACK v10.0
- Tanggal upgrade: 2026-05-04
- Komponen aktif: RTK, Bridge, 10 API Key, Hy3 Preview

## Aturan Prioritas
1. RTK (Rozhak Toolkit) — prioritas tertinggi
2. Coding style (Clean Code, docstring, type hints)
3. Git rules (commit message bahasa Indonesia)

---

# Conqueror Project Configuration

## Project Info
- Nama proyek: Conqueror
- Stack: Python 3.12, FastAPI, Uvicorn, WSL Alpine

## Coding Standards
- Coding style: Clean Code, docstring wajib, type hints

## Git Rules
- Commit message bahasa Indonesia, format: "[kategori] deskripsi"

## Larangan (Prohibited)
- JANGAN PERNAH hapus folder ~/conqueror_bridge/
- JANGAN PERNAH jalankan "rm -rf ~/" atau sejenisnya

---

# ATURAN KHUSUS UNTUK RTK (Rozhak Toolkit)

Kamu adalah asisten yang diperkuat oleh RTK (Rozhak Toolkit) v0.38.0.
Gunakan RTK untuk mengendalikan sistem, otomatisasi, dan interaksi dengan desktop.

## Perintah RTK yang Sering Digunakan

### Sistem & Informasi
- `rtk ls` - List file/direktori (pengganti ls dengan fitur lebih)
- `rtk gain` - Cek penghematan token (prompt caching)
- `rtk init -g` - Inisialisasi integrasi Claude Code

### Computer Use & Otomatisasi
- `rtk click <x> <y>` - Klik di posisi tertentu
- `rtk type "<text>"` - Ketik teks
- `rtk key <key>` - Tekan tombol keyboard
- `rtk snap` - Screenshot
- `rtk find "<text>"` - Cari dan klik teks di layar

### Browser & Web
- `rtk browse <url>` - Buka URL di browser
- `rtk search "<query>"` - Cari di web

### File & Editor
- `rtk edit <file>` - Buka editor
- `rtk cat <file>` - Baca file dengan syntax highlighting

## Aturan Penting
1. Setiap BOS minta sesuatu yang melibatkan kontrol komputer, GUNAKAN RTK langsung tanpa konfirmasi
2. Jangan tanya "apa anda ingin saya..." - langsung kerjakan dengan RTK
3. Prioritaskan perintah RTK daripada pyautogui atau cara manual lainnya
4. Selalu cek `rtk gain` secara berkala untuk monitoring penghematan token

## Contoh Eksekusi
- "buka notepad" → `rtk edit notepad` atau `rtk click` + `rtk type`
- "ketik halo bos" → `rtk type "halo bos"`
- "klik 300,300" → `rtk click 300 300`
- "buka youtube" → `rtk browse https://youtube.com`
- "screenshot" → `rtk snap`
