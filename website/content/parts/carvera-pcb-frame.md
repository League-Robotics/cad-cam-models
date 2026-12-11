---
title: Carvera PCB frame
summary: Bars that bolt to the Carvera C1 bed and hold four 150 × 100 mm circuit board blanks flat, so you can swap one without unbolting the rest.
group: machines
weight: 70
status: draft
repo: carvera
source: https://github.com/Busboombot/carvera-scan/tree/main/design/pcb-frame
facts:
  - [Fits, "The Carvera C1 bed, in its M5 holes"]
  - [Holds, "4 FR4 blanks, 150 × 100 × 1.5 mm"]
  - [Prints, "10 bars: 6 that stay bolted, 4 that lift out"]
hardware:
  - M5 countersunk bolts, one for each hole in the bars (check the length first)
model:
  iso: [-0.9, -1.55, 1.3]
  axes:
    - [x, "to the right; 0 is the inner corner of the bed's front-left anchor"]
    - [y, "toward the back"]
    - [z, "up; 0 is the top of the bed"]
  ends: [Front, Back]
  pieces:
    - {id: perimeter, label: Outside frame, note: "Six bars that stay bolted down", color: "#e8c547", scad: design/pcb-frame/pcb_frame.scad, set: {part: assembly, show: perimeter}}
    - {id: cross, label: Cross, note: "Four bars that lift out to free a board", color: "#f29a00", move: 1, scad: design/pcb-frame/pcb_frame.scad, set: {part: assembly, show: cross}}
    - {id: boards, label: Board blanks, note: "150 × 100 × 1.5", group: Not printed, bought: true, color: "#3cb371", scad: design/pcb-frame/pcb_frame.scad, set: {part: assembly, show: boards}}
    - {id: bed, label: Carvera bed, note: From Makera's drawing, group: Not printed, bought: true, mode: ghost, move: -1, color: "#b9a27a", scad: design/pcb-frame/pcb_frame.scad, set: {part: assembly, show: bed}}
downloads:
  - {name: pcb_corner, title: Front left corner, set_name: Outside frame, note: Print 1, scad: design/pcb-frame/pcb_frame.scad, set: {part: print_corner}, color: "#e8c547"}
  - {name: pcb_front_right, title: Front right, set_name: Outside frame, note: Print 1, scad: design/pcb-frame/pcb_frame.scad, set: {part: print_front_right}, color: "#e8c547"}
  - {name: pcb_left_back, title: Left back, set_name: Outside frame, note: Print 1, scad: design/pcb-frame/pcb_frame.scad, set: {part: print_left_back}, color: "#e8c547"}
  - {name: pcb_right, title: Right side, set_name: Outside frame, note: Print 1, scad: design/pcb-frame/pcb_frame.scad, set: {part: print_right}, color: "#e8c547"}
  - {name: pcb_rail_left, title: "Back rail, left", set_name: Outside frame, note: Print 1, scad: design/pcb-frame/pcb_frame.scad, set: {part: print_rail_left}, color: "#e8c547"}
  - {name: pcb_rail_right, title: "Back rail, right", set_name: Outside frame, note: Print 1, scad: design/pcb-frame/pcb_frame.scad, set: {part: print_rail_right}, color: "#e8c547"}
  - {name: pcb_cy_front, title: "Cross, front", set_name: Cross, note: Print 1, scad: design/pcb-frame/pcb_frame.scad, set: {part: print_cy_front}, color: "#f29a00"}
  - {name: pcb_cy_back, title: "Cross, back", set_name: Cross, note: Print 1, scad: design/pcb-frame/pcb_frame.scad, set: {part: print_cy_back}, color: "#f29a00"}
  - {name: pcb_cx_left, title: "Cross, left", set_name: Cross, note: Print 1, scad: design/pcb-frame/pcb_frame.scad, set: {part: print_cx_left}, color: "#f29a00"}
  - {name: pcb_cx_right, title: "Cross, right", set_name: Cross, note: Print 1, scad: design/pcb-frame/pcb_frame.scad, set: {part: print_cx_right}, color: "#f29a00"}
---

## How it works

Four circuit board blanks lie on the Carvera C1's bed in a 2 × 2 grid. Bars bolted into the bed's M5 holes hold them down: six round the outside and four in a cross in the middle. Each blank's front-left corner is at a fixed place on the bed, so its work origin is always the same.

The bars' edges are 45° slopes that reach 2 mm over the blanks. When a bar first touches the blanks its bottom is still a little above the bed, so tightening the bolt pulls it down and wedges the blanks down and outward. The outside bars have a heel on the bed on their outer side, so they work like a strap clamp.

The outside frame stays bolted down. To take one blank out, lift out the two cross bars along its inner edges. There are no bed holes behind the back blanks, so the back rail has no bolts of its own. The ends of three bars sit in pockets in the rail and hold it down. That is the weakest part of the design.

This is a draft. It hasn't been printed or tried yet. The blank size is a guess to be measured, and so is the bolt length. The plan is to print it in PLA first and make it in aluminium later.

## Printing

Every bar is already turned upside down, top face on the bed, so the slopes and countersinks need no supports. Each one fits a 256 mm bed.

## Putting it together

1. Bolt the outside frame to the bed with M5 countersunk bolts. The front-left corner bar goes over the bed's front-left anchor plate; use the three of its holes that are threaded.
2. Lay the four blanks in.
3. Set the four cross bars between them and bolt them down until they wedge the blanks.
4. To change a blank, unbolt and lift out the two cross bars beside it.
