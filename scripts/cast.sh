#!/usr/bin/env bash
# Swap who answers the phone.   ./scripts/cast.sh            list casts
#                               ./scripts/cast.sh theophany  switch and restart the phone
set -euo pipefail
cd "$(dirname "$0")/.."
if [ $# -eq 0 ]; then
  current=$(cat var/cast 2>/dev/null || sed -n 's/^cast = "\([^"]*\)".*/\1/p' config/obrien.toml)
  for dir in casts/*/; do
    name=$(basename "$dir")
    if [ "$name" = "$current" ]; then echo "* $name"; else echo "  $name"; fi
  done
  exit 0
fi
[[ $1 =~ ^[a-z0-9_-]+$ && -f casts/$1/cast.toml ]] || { echo "No cast called '$1'. Run $0 to list them." >&2; exit 1; }
mkdir -p var
echo "$1" > var/cast
echo "Cast is now: $1"
if command -v systemctl >/dev/null && systemctl is-active --quiet cellmate-pi; then
  sudo systemctl restart cellmate-pi && echo "Phone restarted."
fi
