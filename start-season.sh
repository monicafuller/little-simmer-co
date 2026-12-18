#!/bin/sh
# Start a season on the live page.
# Usage: ./start-season.sh christmas
#        ./start-season.sh fall
#        ./start-season.sh spring
#        ./start-season.sh summer

set -eu

season="${1:-}"
case "$season" in
  christmas|fall|spring|summer) ;;
  *)
    echo "Usage: ./start-season.sh christmas|fall|spring|summer" >&2
    exit 1
    ;;
esac

root=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
src="$root/seasons/$season.js"
dest="$root/season.js"

if [ ! -f "$src" ]; then
  echo "Missing season pack: $src" >&2
  exit 1
fi

cp "$src" "$dest"
echo "Started the $season season. The live page now reads season.js."
echo "Review the site, then commit season.js when you are ready to publish."
