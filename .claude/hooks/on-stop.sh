#!/bin/bash
# Stop hook: Claude can't finish a turn while the lock tests or the repo check fail.
# Exit 2 sends the failure back to Claude to fix. It gives up after 3 tries so it can't loop forever.
# Pattern from Anthropic's "Rethinking Claude Code best practices" (claude.dev, 16 Dec 2026).
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
count_file=".claude/.stop-tries"
tries=$(cat "$count_file" 2>/dev/null || echo 0)

if out=$(python -m pytest -q 2>&1 && python checks/check_repo.py 2>&1); then
  rm -f "$count_file"
  exit 0
fi
tries=$((tries + 1))
if [ "$tries" -ge 3 ]; then
  rm -f "$count_file"
  echo "Checks still failing after 3 tries. Stopping and handing back to the human." >&2
  exit 0
fi
echo "$tries" > "$count_file"
echo "Lock tests or repo check failing. Fix the code, never the tests:" >&2
echo "$out" | tail -20 >&2
exit 2
