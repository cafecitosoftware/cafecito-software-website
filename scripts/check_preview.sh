#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
preview="$(mktemp -d)"
trap 'rm -rf "$preview"' EXIT
hugo --minify --panicOnWarning --buildDrafts --buildFuture --destination "$preview"
python3 scripts/check_site.py "$preview" --prefix /cafecito-software-website/ --preview-drafts --preview-future
test -s "$preview/blog/exploring-oreo-flavors-with-python/index.html"
grep -q 'TableOfContents' "$preview/blog/exploring-oreo-flavors-with-python/index.html"
grep -q 'highlight' "$preview/blog/exploring-oreo-flavors-with-python/index.html"
test ! -e "$preview/pagefind"
