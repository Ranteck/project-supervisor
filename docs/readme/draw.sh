#!/bin/sh
# Draws every .mmd in this folder as light and dark SVG. Needs Node and Chrome.
# Mermaid CLI goes to a temporary folder, so the repository gets no dependency.
set -eu
cd "$(dirname "$0")"
browser=${CHROME:-$(command -v google-chrome-stable || command -v google-chrome || command -v chromium)}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
printf '{"executablePath": "%s"}\n' "$browser" > "$tmp/browser.json"
PUPPETEER_SKIP_DOWNLOAD=1 npm install --prefix "$tmp" --no-fund --no-audit --loglevel=error @mermaid-js/mermaid-cli@12.2.0
for source in *.mmd; do
  name=${source%.mmd}
  for theme in light dark; do
    "$tmp/node_modules/.bin/mmdc" --quiet --puppeteerConfigFile "$tmp/browser.json" \
      --configFile "mermaid-$theme.json" --backgroundColor transparent --no-font-embed \
      --svgId "$name" --input "$source" --output "$name-$theme.svg"
  done
done
