#!/bin/bash
# Usage: render.sh page.html out.pdf   (Letter, headless Chrome, fonts need network on first run)
set -e
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
  --virtual-time-budget=10000 --run-all-compositor-stages-before-draw \
  --print-to-pdf="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")" "file://$(cd "$(dirname "$1")" && pwd)/$(basename "$1")" 2>/dev/null
command -v pdfinfo >/dev/null && pdfinfo "$2" | grep -E "Pages|Page size" || ls -la "$2"
