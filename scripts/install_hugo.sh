#!/usr/bin/env bash
# Install the pinned Linux extended build in CI. Local developers can use the dev container.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
version="$(cat .hugo-version)"
case "$(uname -m)" in
  x86_64) arch=amd64 ;;
  aarch64|arm64) arch=arm64 ;;
  *) echo "Unsupported Linux architecture" >&2; exit 1 ;;
esac
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
archive="hugo_extended_${version}_linux-${arch}.tar.gz"
url="https://github.com/gohugoio/hugo/releases/download/v${version}"
curl --fail --silent --show-error --location --retry 3 "$url/$archive" -o "$tmp/$archive"
curl --fail --silent --show-error --location --retry 3 "$url/hugo_${version}_checksums.txt" -o "$tmp/checksums.txt"
(cd "$tmp"; grep "  $archive\$" checksums.txt | sha256sum --check --strict)
tar -xzf "$tmp/$archive" -C "$tmp" hugo
sudo install -m 0755 "$tmp/hugo" /usr/local/bin/hugo
hugo version
