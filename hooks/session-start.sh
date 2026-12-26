#!/bin/sh
# SessionStart hook for the web-pentest plugin.
# Claude Code does not load a plugin's CLAUDE.md, which holds this library's rules of
# engagement, so this prints a short pointer to it. SessionStart stdout becomes context.
# $1 is the plugin root, passed in by hooks.json.
root="${1:-${CLAUDE_PLUGIN_ROOT:-.}}"
cat <<EOF
The web-pentest plugin's skills are for authorized security testing only. Before acting on any web-pentest skill, read the rules of engagement in ${root}/CLAUDE.md and the shared methodology in ${root}/references/methodology.md. If authorization or scope is unclear, stop and ask before sending any request.
EOF
