#!/bin/sh
# Refresh og-image.png from the current season.js accent colors and announcement.
# Run after ./start-season.sh when you are ready to publish.

set -eu
root=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
python3 "$root/scripts/update-social.py" "$root/season.js" "$root/og-image.png"
echo "Updated og-image.png from season.js."