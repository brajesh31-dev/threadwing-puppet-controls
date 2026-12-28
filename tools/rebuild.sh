#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")/.."
python tools/extract-layers.py
python tools/build-flagships.py
python tools/write-contracts.py
python tests/static.py
node --check tests/browser.mjs
