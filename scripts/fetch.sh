#!/bin/sh
# Download Glottolog's CLDF tables (languages, values, codes) at the latest release into archive/raw/ (not committed).
set -eu
cd "$(dirname "$0")/.."
mkdir -p archive/raw
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
tag=$(curl -sSf -A "$UA" ${GITHUB_TOKEN:+-H "Authorization: Bearer $GITHUB_TOKEN"} https://api.github.com/repos/glottolog/glottolog-cldf/releases/latest | python3 -c "import json,sys; print(json.load(sys.stdin)['tag_name'])")
for f in languages.csv values.csv codes.csv; do
  curl -sSf -A "$UA" -o "archive/raw/$f" "https://raw.githubusercontent.com/glottolog/glottolog-cldf/$tag/cldf/$f"
done
echo "$tag" > archive/release.txt
