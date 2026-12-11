#!/bin/bash
# Export every print of the gripper family into gripper/stl/, in print orientation.
#   frames/  nezha_frame (base plate down), 9g_frame (on its back wall; the Cutebot's and
#            the two-plate robot's: one print), standard_frame (LEGO face down)
#   arms/    the gear arms: nezha_drive_arm (cross hub, on the Nezha motor's axle),
#            9g_spline_arm, standard_spline_arm (on the servo's spline) and idler_arm
#            (every frame's second arm, on a LEGO axle)
#   mounts/  two_plate_block (between the two-plate robot's plates), cutebot_tab (on the
#            Cutebot Pro's nose)
#   posts/   the EV3 ball caster's post, one per height: level, low, front (two-plate
#            robot), cutebot (also the Nezha frame's)
#   jaws/    the swappable jaws, left and right: ball, cube, cube_low, cube_short, can
# Usage: bash gripper/make.sh [group ...]   (default: all)
set -e
cd "$(dirname "$0")"
S="openscad --backend=manifold"
command -v openscad > /dev/null || S="/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD --backend=manifold"
out() { mkdir -p "stl/$1"; echo "gripper/stl/$1/$2.stl"; $S -o "stl/$1/$2.stl" "${@:3}" 2>&1 | grep -iE '^error|warning:' || true; }

for g in ${*:-frames arms mounts posts jaws}; do case $g in
frames)
  out frames nezha_frame -D 'part="frame"' nezha.scad
  out frames 9g_frame -D 'part="print_frame"' -D '$fn=64' two_plate.scad
  out frames standard_frame -D 'part="frame"' standard.scad ;;
arms)
  out arms nezha_drive_arm -D 'part="nub_print"' -D side=-1 -D '$fn=72' lib/jaws.scad
  out arms idler_arm -D 'part="nub_print"' -D side=1 -D '$fn=72' lib/jaws.scad
  out arms 9g_spline_arm -D 'part="spline_arm"' -D 'servo="9g"' lib/servo_frame.scad
  out arms standard_spline_arm -D 'part="spline_arm"' standard.scad ;;
mounts)
  out mounts two_plate_block -D 'part="print_block"' -D '$fn=64' two_plate.scad
  out mounts cutebot_tab -D 'part="print_tab"' -D '$fn=64' cutebot.scad ;;
posts)
  for st in level low front; do
    out posts post_$st -D 'part="print_post"' -D "stance=\"$st\"" -D '$fn=64' two_plate.scad
  done
  out posts post_cutebot -D 'part="print_post"' -D '$fn=64' cutebot.scad ;;
jaws)
  for a in ball cube cube_low cube_short can; do for side in left right; do
    n=-1; [ $side = right ] && n=1
    out jaws ${a}_$side -D 'part="print"' -D "arm=\"$a\"" -D side=$n lib/jaws.scad
  done; done ;;
*) echo "unknown group $g" >&2; exit 1 ;;
esac; done
