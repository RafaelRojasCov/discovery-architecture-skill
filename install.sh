#!/usr/bin/env bash
# Instalación manual del skill discovery-architecture y sus subagentes.
# Uso: ./install.sh <claude|gemini|antigravity> [--dry-run]
# Si el destino ya existe, se mueve a ~/.discovery-architecture-backups/<fecha>/
# (nunca se borra).
set -euo pipefail

TARGET="${1:-}"
DRY=""
[[ "${2:-}" == "--dry-run" ]] && DRY=1
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
STAMP="$(date +%Y%m%d-%H%M%S)"

run() { if [[ -n "$DRY" ]]; then echo "[dry-run] $*"; else "$@"; fi; }

# Los respaldos van fuera de las carpetas que escanean los agentes, para que una
# copia antigua no se cargue como skill o agente duplicado.
BACKUP_DIR="$HOME/.discovery-architecture-backups/$STAMP"
backup() {
  local dest="$1"
  if [[ -e "$dest" ]]; then
    local to="$BACKUP_DIR${dest#$HOME}"
    echo "Existe $dest → respaldo en $to"
    run mkdir -p "$(dirname "$to")"
    run mv "$dest" "$to"
  fi
}

install_skill() {
  local dir="$1"
  run mkdir -p "$dir"
  backup "$dir/discovery-architecture"
  run cp -R "$SRC/skills/discovery-architecture" "$dir/discovery-architecture"
  echo "Skill → $dir/discovery-architecture"
}

# Copia un agente canónico; si se indica tools, lo añade al frontmatter (Claude).
install_agent() {
  local file="$1" dest_dir="$2" dest_name="$3" tools="${4:-}"
  local dest="$dest_dir/$dest_name"
  run mkdir -p "$dest_dir"
  backup "$dest"
  if [[ -n "$DRY" ]]; then echo "[dry-run] escribir $dest"; return; fi
  if [[ -n "$tools" ]]; then
    awk -v tools="$tools" 'NR>1 && /^---$/ && !done {print "tools: " tools; print "model: inherit"; done=1} {print}' \
      "$SRC/agents/$file" > "$dest"
  else
    cp "$SRC/agents/$file" "$dest"
  fi
  echo "Agente → $dest"
}

case "$TARGET" in
  claude)
    install_skill "$HOME/.claude/skills"
    install_agent arch_decision_researcher.md "$HOME/.claude/agents" arch-decision-researcher.md "Read, Grep, Glob, WebSearch, WebFetch"
    install_agent arch_consistency_auditor.md "$HOME/.claude/agents" arch-consistency-auditor.md "Read, Grep, Glob, Bash"
    echo "Listo. Abre una sesión nueva de Claude Code."
    ;;
  gemini)
    install_skill "$HOME/.agents/skills"
    install_agent arch_decision_researcher.md "$HOME/.gemini/agents" arch-decision-researcher.md
    install_agent arch_consistency_auditor.md "$HOME/.gemini/agents" arch-consistency-auditor.md
    echo "Listo. Abre una sesión nueva de Gemini CLI y revisa /skills."
    ;;
  antigravity)
    dest="$HOME/.gemini/config/plugins/discovery-architecture"
    backup "$dest"
    run mkdir -p "$dest"
    run cp -R "$SRC/plugin.json" "$SRC/README.md" "$SRC/README.es-CL.md" "$SRC/skills" "$SRC/agents" "$dest/"
    echo "Plugin → $dest"
    echo "Listo. Recarga la ventana o reinicia Antigravity."
    ;;
  *)
    echo "Uso: $0 <claude|gemini|antigravity> [--dry-run]" >&2
    exit 2
    ;;
esac
