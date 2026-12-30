#!/usr/bin/env bash
# Build from scratch; only production output may be indexed or deployed.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
hugo version | grep -F "v$(cat .hugo-version)" | grep -F '+extended'
rm -rf public
hugo --minify --panicOnWarning
pagefind --site public
python3 scripts/check_site.py public --prefix /cafecito-software-website/ --search-index
