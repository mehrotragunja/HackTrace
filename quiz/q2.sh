#!/usr/bin/env bash
answer="$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]' | xargs)"
[[ "$answer" == "router" ]] && echo "Correct" || echo "Incorrect"
