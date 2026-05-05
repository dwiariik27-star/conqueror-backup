#!/bin/bash
# SessionStart Hook - Runs at Claude Code session start
# Displays welcome info and checks system state

CLAUDE_DIR="$HOME/.claude"
MEMORY_DIR="$CLAUDE_DIR/projects"

echo "=== Conqueror Session Start ==="
echo "Time: $(date -Iseconds)"
echo "User: $(whoami)"
echo "PWD: $(pwd)"

# Check RTK availability
if command -v rtk &> /dev/null; then
    echo "RTK: Available ($(rtk --version 2>/dev/null || echo 'unknown version'))"
else
    echo "RTK: NOT FOUND"
fi

# Check Python environment
if command -v python3 &> /dev/null; then
    echo "Python: $(python3 --version 2>&1)"
else
    echo "Python: NOT FOUND"
fi

# Show memory status
MEMORY_COUNT=$(find "$MEMORY_DIR" -name "*.md" 2>/dev/null | wc -l)
echo "Memory files: $MEMORY_COUNT"

echo "=== Ready ==="

exit 0
