#!/bin/bash
# Export the tag hats into tag_hats/stl/, in print orientation, and draw tag_hats/views/.
#   pinned       the pinned tag hat (pinned.scad), label face down
# The lift-off hats (can_tag_hat, hat_nameplate) are Eric's Tinkercad designs: tools in README.md.
# Usage: bash tag_hats/make.sh
set -e
cd "$(dirname "$0")"
command -v openscad > /dev/null || PATH="$PATH:/Applications/OpenSCAD.app/Contents/MacOS"
S="openscad --backend=manifold"
out() { echo "tag_hats/stl/$1.stl"; $S --export-format=binstl -o "stl/$1.stl" "${@:2}" 2>&1 | grep -iE '^error|warning:' || true; }
out pinned -D 'part="print"' pinned.scad
mkdir -p views
uv run ../tools/four_view.py views/pinned.png "Pinned tag hat (draft 2, 2026-12-17)" pinned.scad -D 'part="assembly"' -D 'show="hat"' \
  --note "9 x 7 cells: two 7-hole beams, a 4 thick flat flush with their tops. Grooves 0.5 wide, 0.2 deep, 53.975 (2 1/8 in) apart both ways. Prints this face down."
cp views/pinned.png ../view/tag_hat_pinned.png
