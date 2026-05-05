# Conqueror default .bashrc (aman)
export PATH="$HOME/.local/bin:$PATH"

# Alias cfree
cfree() {
    export ANTHROPIC_AUTH_TOKEN="freecc"
    export ANTHROPIC_BASE_URL="http://127.0.0.1:8082"
    claude --model "tencent/hy3-preview:free"
}
