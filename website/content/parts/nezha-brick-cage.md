---
title: Nezha brick cage
summary: A cage around the Nezha breakout board, so it can be mounted any way up. Four flat prints and 11 LEGO pins.
group: frames
weight: 20
status: draft
source: https://github.com/League-Robotics/cad-cam-models/blob/main/scad/brick_frame.scad
facts:
  - [Fits, "ELECFREAKS Nezha Breakout Board V2, with its micro:bit"]
  - [Size, "11 × 11 LEGO units, 6 high"]
  - [Prints, "4: two sides and two end bars"]
  - [Mounts with, LEGO Technic pins]
hardware:
  - 11 LEGO friction pins, 2 studs long
model:
  iso: [-1.0, -1.4, 0.9]
  axes:
    - [x, "along the board; the micro:bit end at −x, the motor sockets at +x"]
    - [y, "across the board; the J side at +y, the IIC side at −y"]
    - [z, "up; 0 is the underside of the board"]
  ends: [micro:bit end, Motor end]
  pieces:
    - {id: side_j, label: J side, note: "Bottom rail, top rail and two corner posts", color: "#e8c547", move: 1, scad: scad/brick_frame.scad, set: {part: side_j}}
    - {id: side_iic, label: IIC side, note: The J side's mirror image, color: "#f29a00", move: -1, scad: scad/brick_frame.scad, set: {part: side_iic}}
    - {id: bar_bottom, label: Bottom end bar, note: Pins into the board's end holes, color: "#4a7fd0", scad: scad/brick_frame.scad, set: {part: bar_bottom}}
    - {id: bar_top, label: Top end bar, note: The same print as the bottom one, color: "#4a7fd0", scad: scad/brick_frame.scad, set: {part: bar_top}}
    - {id: pins, label: LEGO pins, note: "11, 2 studs long", group: Not printed, bought: true, color: "#3b3e41", scad: scad/brick_frame.scad, set: {part: pins}}
    - {id: brick, label: Nezha breakout board, note: "Our measured stand-in, with the micro:bit", group: Not printed, bought: true, color: "#d8d8d8", scad: scad/brick_frame.scad, set: {part: brick}}
downloads:
  - {name: side_j, title: J side, set_name: Cage, note: Print 1, stl: grippers/brick_frame/side_j.stl, color: "#e8c547"}
  - {name: side_iic, title: IIC side, set_name: Cage, note: Print 1, stl: grippers/brick_frame/side_iic.stl, color: "#f29a00"}
  - {name: end_bar, title: End bar, set_name: Cage, note: Print 2, stl: grippers/brick_frame/end_bar.stl, color: "#4a7fd0"}
  - {name: plate, title: All four pieces, set_name: One bed, note: "Both sides and both end bars on one bed, 122 × 114 mm", stl: grippers/brick_frame/plate.stl, color: "#e8c547"}
---

## How it works

The cage is the edges of a box around the Nezha brick: a ring at the bottom, a ring at the top, and a post up each corner. Every edge is full of LEGO pin holes, so you can turn the brick any way up and attach it from any side. One idea is to stand it on its motor end at the front of a robot, with the display and switch facing forward.

There is a 6.2 mm gap between the brick and the cage on every side for the cables. A pad crosses the gap at each of the brick's four side pin holes, and that is where the cage pins to the brick. The brick has an arch in front of each of those holes, and each pad has a matching rounded tab that fits into it.

The top ring sits 4.1 mm above the highest point of the brick, so a plate laid across the top clears the button. The micro:bit end has no bars, so the micro:bit can still slide out.

This is a first draft. Check the fit on your own brick before you build on it.

## Printing

Each piece prints flat on its outer face, the way the files are turned. Print one J side, one IIC side and two end bars, or the file with all four on one bed.

## Putting it together

1. Pin the bottom end bar to the brick's motor end. It takes three of the brick's five end holes.
2. Push pins into the brick's four side holes, and into both ends of both end bars.
3. Hold the top end bar in place and slide each side on from its side. It takes all its pins at once.
