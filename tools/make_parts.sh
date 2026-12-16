#!/bin/bash
# Regenerate every printable part under grippers/, in print orientation.
#   gripper/stl              the gripper family (2026-12-10): gripper/make.sh (frames, arms, mounts,
#                            posts, jaws); the old gripper sets are in archive/grippers/
#   grippers/tilt_table      the friction camera tilt table (2026-11-01): plate (print two; the second
#                            turned over snaps onto the first; with the click teeth), plate_x2 (both
#                            on one bed), plate_smooth (no clicks: the first print)
#   grippers/brick_frame     the cage round the Nezha brick (2026-11-02): plate (all four pieces on one
#                            bed), side_j, side_iic, end_bar (print two), each on its outer face;
#                            11 2L pins to put it together
#   grippers/hwline_case     the LEGO tray for the HiWonder 8-channel line follower (2026-12-08): one print, underside down
#   grippers/technic_plate   a flat Technic plate, one unit thick, 19 x 3 (2026-12-13): one print, flat
#   grippers/pi_camera_case  (printed and assembled 2026-12-13): the Pi case with a camera lid and a 1/4-20 mount, one STL per print
#   grippers/pi_camera_mount a 3 x 3 LEGO base with weld posts for a Camera Module 3, facing up (draft 2026-12-15): one print, flat
#   grippers/battery_holder_base  the LEGO base under the 4 x 18650 holder (mockup 2026-12-15): one print, flat
#   grippers/huskylens_case  the LEGO tray for the HuskyLens (2026-11-14): one print, back face down
#   grippers/pi_frame        the open frame round a Raspberry Pi (2026-11-03): plate (all five pieces on
#                            one bed), base (with the weld posts), window (print two), top_bar (print
#                            two); 8 2L pins
# Usage: bash tools/make_parts.sh [set ...]   (default: all sets)
set -e
cd "$(dirname "$0")/.."
S="openscad --backend=manifold"
command -v openscad > /dev/null || S="/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD --backend=manifold"
out() { mkdir -p "grippers/$1"; echo "grippers/$1/$2.stl"; $S -o "grippers/$1/$2.stl" "${@:3}" 2>&1 | grep -iE '^error|warning:' || true; }

sets=${*:-"gripper tilt_table brick_frame pi_frame huskylens_case hwline_case technic_plate pi_camera_case pi_camera_mount battery_holder_base"}
for s in $sets; do case $s in
gripper)
  bash gripper/make.sh ;;
tilt_table)
  out tilt_table plate -D 'part="plate"' scad/tilt_table.scad
  out tilt_table plate_x2 -D 'part="print"' scad/tilt_table.scad
  out tilt_table plate_smooth -D 'part="plate"' -D 'clicks=0' scad/tilt_table.scad ;;
brick_frame)
  out brick_frame plate -D 'part="print"' -D '$fn=64' scad/brick_frame.scad
  for p in side_j side_iic end_bar; do out brick_frame $p -D "part=\"print_$p\"" -D '$fn=64' scad/brick_frame.scad; done ;;
hwline_case)
  out hwline_case hwline_case -D 'part="print"' -D '$fn=64' scad/hwline_case.scad ;;
technic_plate)
  out technic_plate technic_plate_19x3 -D 'part="print"' scad/technic_plate.scad ;;
pi_camera_case)
  for p in case lid_large lid_small mount keys; do out pi_camera_case $p -D "part=\"$p\"" scad/pi_camera_case.scad; done ;;
pi_camera_mount)
  out pi_camera_mount pi_camera_mount -D 'part="print"' scad/pi_camera_mount.scad ;;
battery_holder_base)
  out battery_holder_base battery_holder_base -D 'part="print"' scad/battery_holder_base.scad ;;
huskylens_case)
  out huskylens_case huskylens_case -D 'part="print"' -D '$fn=64' scad/huskylens_case.scad ;;
pi_frame)
  out pi_frame plate -D 'part="print"' -D '$fn=64' scad/pi_frame.scad
  for p in base window top_bar; do out pi_frame $p -D "part=\"print_$p\"" -D '$fn=64' scad/pi_frame.scad; done ;;
esac; done
