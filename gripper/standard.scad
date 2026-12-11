// The gripper on a standard-size hobby servo: one of the gripper family's three
// frames (README.md). Everything is lib/servo_frame.scad with servo = "standard"
// (the default there); this file only names the set. The caster posts don't fit
// this frame yet (the user, 2026-12-10: may be redone later).
//
// part: "assembly" (servo y up on screen), "frame" (its print: LEGO face on the
// bed), "spline_arm" (the driven arm, on the servo's spline), "idler_arm",
// "clash" (what the arms hit at theta; empty = clear). show, ext, theta: as
// lib/servo_frame.scad.

include <lib/servo_frame.scad>
servo = "standard";
