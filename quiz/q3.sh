#!/usr/bin/env bash
answer="$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]' | xargs)"
case "$answer" in
  ifconfig|ip|"ip addr"|"ip address") echo "Correct" ;;
  *) echo "Incorrect" ;;
esac
