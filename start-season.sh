#!/bin/sh
# Start a season on the live page.
# Usage: ./start-season.sh winter
#        ./start-season.sh fall
#        ./start-season.sh spring
#        ./start-season.sh summer

set -eu

season="${1:-}"
case "$season" in
  winter|fall|spring|summer) ;;
  *)
    echo "Usage: ./start-season.sh winter|fall|spring|summer" >&2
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
"$root/update-social.sh"
if command -v python3 >/dev/null 2>&1; then
  python3 "$root/scripts/build_scent_guide.py" || true
fi
echo "Started the $season season. The live page now reads season.js."
echo "Preview in the browser at /?preview=$season before you publish, if you like."
echo "Copacker handoff for this season: fulfillment/season-$season.md"
echo "Review the site, then commit season.js and og-image.png when you are ready to publish."
echo "If you changed ingredients, also run: python3 scripts/build-labels.py"
