#!/bin/bash
# PreToolUse hook: runs before every Bash call Claude Code makes in this repo.
# Exit 2 blocks the call and the message on stderr goes back to Claude. Exit 0 = no decision.
# Needs jq. A hook is a lock: it fires whatever the prompt or CLAUDE.md says. [S10]
input=$(cat)
command=$(jq -er '.tool_input.command // ""' <<<"$input") || { echo "Blocked: can't read hook input" >&2; exit 2; }

if [[ "$command" =~ (^|[;&|[:space:]])(rm|curl|wget)([[:space:]]|$) ]]; then
  echo "Blocked by .claude/hooks/block-dangerous.sh: rm, curl and wget are not allowed in this repo." >&2
  exit 2
fi
if [[ "$command" == *".env"* ]]; then
  echo "Blocked: commands that touch .env are not allowed." >&2
  exit 2
fi
exit 0
