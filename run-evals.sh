#!/usr/bin/env bash
# One-step eval runner for Mac and Linux.
# Start it with:  bash run-evals.sh   (or type "bash " and drag this file into Terminal)
# It asks for your API key without showing it, never saves it, and writes the results to results.txt.

cd "$(dirname "$0")" || exit 1

PY=$(command -v python3 || command -v python)
if [ -z "$PY" ] || ! "$PY" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)'; then
  echo "You need Python 3.11 or newer. Install it from https://www.python.org/downloads/ then run this again."
  exit 1
fi

echo "1/4 Setting up (first time takes a minute)..."
[ -d .venv ] || "$PY" -m venv .venv || exit 1
. .venv/bin/activate
pip install -q -r requirements.txt || { echo "Install failed. Copy the error above into the chat."; exit 1; }

echo "2/4 Running the 17 free lock tests..."
python -m pytest -q -p no:cacheprovider || { echo "Lock tests failed. Copy the output above into the chat."; exit 1; }

echo
echo "3/4 Paste your Claude API key and press Enter."
echo "    (Nothing will appear as you paste. That's normal. It's not saved anywhere.)"
read -rs ANTHROPIC_API_KEY
echo
if [ -z "$ANTHROPIC_API_KEY" ]; then echo "No key entered. Stopping."; exit 1; fi
export ANTHROPIC_API_KEY

echo "4/4 Running the 3 evals (a few minutes)..."
{
  echo "Eval results, $(date '+%d %b %Y %H:%M'), model: ${AGENT_MODEL:-claude-sonnet-5-5}"
  for a in extractor support research; do
    echo; echo "=== $a ==="
    python -m agents.$a.run_evals 2>&1
  done
} | tee results.txt

unset ANTHROPIC_API_KEY
echo
echo "Done. Your results are in results.txt in this folder. Open it, copy everything, and paste it into the chat."
