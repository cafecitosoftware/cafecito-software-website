#!/usr/bin/env bash
# Prefer a locally installed actionlint; otherwise download the pinned verified Linux release.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
if command -v actionlint >/dev/null; then
  actionlint -color
  exit
fi
version=1.7.12
case "$(uname -m)" in
  x86_64) arch=amd64 ;;
  aarch64|arm64) arch=arm64 ;;
  *) echo "Install actionlint manually for this architecture." >&2; exit 1 ;;
esac
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
archive="actionlint_${version}_linux_${arch}.tar.gz"
url="https://github.com/rhysd/actionlint/releases/download/v${version}"
curl --fail --silent --show-error --location --retry 3 "$url/$archive" -o "$tmp/$archive"
curl --fail --silent --show-error --location --retry 3 "$url/actionlint_${version}_checksums.txt" -o "$tmp/checksums.txt"
(cd "$tmp"; grep "  $archive\$" checksums.txt | sha256sum --check --strict)
tar -xzf "$tmp/$archive" -C "$tmp" actionlint
"$tmp/actionlint" -color
