#!/bin/bash
# PreToolUse Hook - Runs before tool execution
# Log tool usage for auditing

TOOL_NAME="$1"
INPUT="$2"

LOG_DIR="$HOME/.claude/logs"
mkdir -p "$LOG_DIR"

echo "[$(date -Iseconds)] PreToolUse: $TOOL_NAME" >> "$LOG_DIR/tool_usage.log"
echo "  Input: $INPUT" >> "$LOG_DIR/tool_usage.log"

# Block dangerous commands
if echo "$INPUT" | grep -qE "rm\s+-rf\s+/(home|root|usr|bin|sbin|etc)"; then
    echo "BLOCKED: Dangerous rm command detected"
    exit 1
fi

# Allow all other commands
exit 0
