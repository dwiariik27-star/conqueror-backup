---
name: file-organizer
description: Organize project files by type, clean up temporary files, and suggest better project structure
---

# File Organizer Skill

When organizing project files:

1. **Scan the project structure** with `find` or `ls -la` to understand current layout
2. **Group files by type**:
   - Source: `.py`, `.js`, `.ts`, `.go`, `.rs`, etc.
   - Config: `.json`, `.yaml`, `.toml`, `.ini`, `.env`
   - Docs: `.md`, `.txt`, `.rst`
   - Tests: `*_test.py`, `test_*.py`, `*.test.js`
   - Temp: `.tmp`, `.log`, `.cache`, `__pycache__`, `.DS_Store`
3. **Suggest directory structure**:
   - `src/` for source code
   - `tests/` for test files
   - `docs/` for documentation
   - `config/` or `settings/` for configuration
   - `scripts/` for utility scripts
   - `data/` for data files
4. **Clean up**: Remove `__pycache__`, `.pyc`, `.tmp`, `.log` files when safe
5. **Update imports** if files are moved (Python: update sys.path or use relative imports)

Always ask before deleting files. Provide a clear before/after structure visualization.
