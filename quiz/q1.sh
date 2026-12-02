#!/usr/bin/env bash
answer="$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]' | xargs)"
[[ "$answer" == "internet protocol" ]] && echo "Correct" || echo "Incorrect"
