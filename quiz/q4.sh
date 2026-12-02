#!/usr/bin/env bash
answer="$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]' | xargs)"
case "$answer" in
  "network layer"|"layer 3"|3) echo "Correct" ;;
  *) echo "Incorrect" ;;
esac
