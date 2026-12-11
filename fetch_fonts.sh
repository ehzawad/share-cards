#!/bin/sh
# Inter and Manrope from the Google Fonts repository (SIL Open Font License 1.1).
set -e
D=${1:-fonts}; mkdir -p "$D"
curl -fsSL -o "$D/Inter.ttf"   "https://github.com/google/fonts/raw/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf"
curl -fsSL -o "$D/Manrope.ttf" "https://github.com/google/fonts/raw/main/ofl/manrope/Manrope%5Bwght%5D.ttf"
echo "fonts in $D"
