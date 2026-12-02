#!/usr/bin/env bash
answer="$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]' | xargs)"
case "$answer" in
  dns|"domain name system") echo "Correct" ;;
  *) echo "Incorrect" ;;
esac
