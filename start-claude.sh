#!/bin/bash

clear
echo "============================================"
echo "  CONQUEROR v9.0 — RTK + HY3 PREVIEW"
echo "============================================"
echo ""

# 1. PATH
export PATH="$HOME/.local/bin:$PATH"

# 2. Export API Keys untuk Bridge
export OPENROUTER_API_KEYS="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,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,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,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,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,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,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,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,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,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"

# 3. Bersihkan cache
echo "[CLEAN] Membersihkan cache..."
rm -rf ~/.claude/cache 2>/dev/null

# 3. Bunuh Bridge lama
pkill -f "bridge.py" 2>/dev/null
sleep 1

# 4. Nyalakan Bridge
echo "[BRIDGE] Menyalakan..."
cd /root/conqueror_bridge
python3 bridge.py &
BRIDGE_PID=$!

# 5. Tunggu Bridge siap
echo -n "[WAIT] Menunggu Bridge"
for i in $(seq 1 20); do
    if curl -s --fail http://127.0.0.1:8082/ > /dev/null 2>&1; then
        echo " Siap! ($((i*1))s)"
        break
    fi
    echo -n "."
    sleep 1
done

# 6. Set env Claude Code
export ANTHROPIC_AUTH_TOKEN="freecc"
export ANTHROPIC_BASE_URL="http://127.0.0.1:8082"

# 7. Jalan Claude Code
echo ""
echo "============================================"
echo "  CLAUDE CODE + RTK + HY3 PREVIEW"
echo "  Token hemat 60-90%!"
echo "============================================"
echo ""
claude --model "tencent/hy3-preview:free" --enable-auto-mode

# 8. Bersihkan setelah exit
echo ""
echo "[EXIT] Menutup Bridge..."
kill $BRIDGE_PID 2>/dev/null
echo ""
echo "============================================"
echo "  SESI SELESAI"
echo "============================================"
echo ""
echo "Cek penghematan token:"
echo "  rtk gain"
echo "  rtk gain --graph"
echo ""
