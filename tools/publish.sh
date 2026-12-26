#!/bin/sh
# Publish new color pages right away. Usage: sh tools/publish.sh "message"  (run from the repo root)
python3 tools/publish-color-pages.py && git checkout -q -- tools/__pycache__ 2>/dev/null
git add art index.html tools/*.py tools/*.sh tools/ch1run_specs && git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Aftn7A7UD3Y7CjZTF4wz3v" && git pull -q --no-rebase --no-edit 2>&1 | tail -3; git push -q 2>&1 | tail -2; git fetch -q; git status -sb | head -1; git log --oneline -1
