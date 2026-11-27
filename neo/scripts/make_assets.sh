#!/usr/bin/env bash
# Regenerates NeoTube launcher icon / banner / in-app logo from neo/branding/*.svg
# Needs: rsvg-convert (librsvg), font "Fira Sans" installed.
set -euo pipefail
cd "$(dirname "$0")/.."
B=branding; R=res
rsvg-convert -w 320 -h 320 $B/mark.svg   -o $R/mipmap-nodpi/app_icon.png
rsvg-convert -w 320 -h 320 $B/mark.svg   -o $R/mipmap-nodpi-v30/app_icon.png
rsvg-convert -w 320 -h 320 $B/mark.svg   -o $R/mipmap-nodpi/app_icon_alt.png
rsvg-convert -w 640 -h 360 $B/banner.svg -o $R/mipmap-nodpi/app_banner.png
for n in app_logo app_logo_semi_red app_logo_semi_grey; do
  rsvg-convert -w 180 -h 180 $B/mark.svg -o $R/mipmap-nodpi/$n.png
done
echo "assets ok"
