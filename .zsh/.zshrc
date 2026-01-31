# Project-specific .zshrc for analytics_using_duckdb
# This is loaded when ZDOTDIR points to this directory

# Load user's global .zshrc first (if it exists)
if [[ -f "$HOME/.zshrc" ]]; then
    source "$HOME/.zshrc"
fi

# Initialize Starship prompt (from pixi environment)
if [[ -x "$PIXI_PROJECT_ROOT/.pixi/envs/default/bin/starship" ]]; then
    eval "$($PIXI_PROJECT_ROOT/.pixi/envs/default/bin/starship init zsh)"
fi

# Set terminal title
print -Pn "\e]0;DuckDB Analytics - %~\a"

# Project-specific aliases
alias duckdb-ui='pixi run duckdb-ui'
alias python='pixi run python'
alias activate='echo "Using pixi environment at $PIXI_PROJECT_ROOT/.pixi/envs/default"'

# Show project info on terminal start
echo "📊 DuckDB Analytics Project (Pixi Environment)"
echo "   Python: $(pixi run python --version 2>&1)"
echo "   DuckDB: $(pixi run duckdb --version 2>&1 | head -1)"
echo "   Starship: $(pixi run starship --version 2>&1 | head -1)"
echo ""
