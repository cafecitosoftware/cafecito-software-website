#!/usr/bin/env bash
# Audit the generated production site at its real project URL prefix.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
test -s public/index.html
test -s public/pagefind/pagefind.js
root="$(mktemp -d)"
server=""
cleanup() {
  if [[ -n "$server" ]]; then kill "$server" 2>/dev/null || true; fi
  rm -rf "$root"
}
trap cleanup EXIT
mkdir -p .audit
ln -s "$PWD/public" "$root/cafecito-software-website"
port="${AUDIT_PORT:-8131}"
python3 -m http.server "$port" --bind 127.0.0.1 --directory "$root" >.audit/http.log 2>&1 &
server=$!
url="http://127.0.0.1:$port/cafecito-software-website/"
curl --fail --silent --retry 8 --retry-connrefused "$url" >/dev/null
kill -0 "$server"
if [[ -z "${CHROME_PATH:-}" ]]; then
  if command -v google-chrome >/dev/null; then
    CHROME_PATH="$(command -v google-chrome)"
  elif [[ -x "$(node -p 'require("playwright").chromium.executablePath()')" ]]; then
    CHROME_PATH="$(node -p 'require("playwright").chromium.executablePath()')"
  else
    CHROME_PATH="$(command -v chromium || command -v chromium-browser || true)"
  fi
fi
if [[ -z "$CHROME_PATH" || ! -x "$CHROME_PATH" ]]; then
  echo "Install Chrome/Chromium or run npm exec -- playwright install chromium." >&2
  exit 1
fi
export CHROME_PATH
node scripts/check_search.cjs "$url"
for mode in mobile desktop; do
  flags=()
  if [[ "$mode" == desktop ]]; then flags+=(--preset=desktop); fi
  lighthouse "$url" "${flags[@]}" --only-categories=performance,accessibility,best-practices,seo --output=json --output-path=".audit/lighthouse-$mode.json" --chrome-flags="--headless --no-sandbox" --quiet
done
python3 - <<'PY'
import json
from pathlib import Path

for mode in ("mobile", "desktop"):
    report = json.loads(Path(f".audit/lighthouse-{mode}.json").read_text())
    scores = {name: round(value["score"] * 100) for name, value in report["categories"].items()}
    print(f"{mode}: {scores}")
    for category, minimum in {"performance": 95, "accessibility": 100, "best-practices": 100, "seo": 100}.items():
        if scores[category] < minimum:
            raise SystemExit(f"{mode}: {category} score {scores[category]} below {minimum}")
PY
