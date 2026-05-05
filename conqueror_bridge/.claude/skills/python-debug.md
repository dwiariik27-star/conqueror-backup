---
name: python-debug
description: Debug Python code with traceback analysis, breakpoint insertion, and common error diagnosis
---

# Python Debug Skill

When debugging Python code:

1. **Read the traceback** - Identify the exact file, line number, and error type
2. **Check common issues**:
   - ImportError/ModuleNotFoundError → check PYTHONPATH, virtual env
   - NameError → check variable scope, typos
   - TypeError → check function signatures, argument types
   - AttributeError → check object type, None values
   - IndentationError → check mixed tabs/spaces
3. **Insert breakpoints** if needed: `import pdb; pdb.set_trace()` or `breakpoint()`
4. **Run with verbose output**: `python -v script.py` or `python -m pdb script.py`
5. **Check dependencies**: `pip list` or `pip show <package>`
6. **Review recent changes** with `git diff` to isolate the issue

Always provide the root cause and a fix, not just error identification.
