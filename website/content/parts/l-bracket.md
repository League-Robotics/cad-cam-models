---
title: 5 × 5 L bracket
summary: Two 5 × 5 grids of LEGO pin holes at a right angle, with flat inside faces.
group: frames
weight: 40
source: https://github.com/League-Robotics/cad-cam-models/blob/main/scad/l_bracket.scad
facts:
  - [Legs, "2, each a 5 × 5 grid of pin holes"]
  - [Prints, "1, on the outer face of one leg"]
  - [Mounts with, LEGO Technic pins]
hardware:
  - LEGO friction pins, 2 studs long
model:
  iso: [-1.0, -1.45, 0.85]
  axes:
    - [x, "across the base, away from the wall"]
    - [y, "along the corner"]
    - [z, "up the wall; 0 is the underside of the base"]
  pieces:
    - {id: bracket, label: L bracket, note: "From outside, each leg looks like a 5 × 5 plate of holes", color: "#e8c547", scad: scad/l_bracket.scad, set: {part: bracket}}
    - {id: pins, label: LEGO pins, note: A few 2-stud pins, pushed in from outside, group: Not printed, bought: true, color: "#3b3e41", scad: scad/l_bracket.scad, set: {part: pins}}
downloads:
  - {name: l_bracket, title: L bracket, set_name: Bracket, note: Print 1, scad: scad/l_bracket.scad, set: {part: print, $fn: 64}, color: "#e8c547"}
  - {name: l_bracket_x2, title: Two L brackets, set_name: Bracket, note: Two side by side on one bed, scad: scad/l_bracket.scad, set: {part: print_x2, $fn: 64}, color: "#e8c547"}
---

## How it works

Two legs meet at a right angle. Each leg is one LEGO unit thick and has a full 5 × 5 grid of pin holes, so from outside it looks like a 5 × 5 plate.

The holes go in from the outside only. A 2-stud pin goes all the way in, and its other half stands out of the outer face for the next part. A 1 mm skin covers the holes on the inside, so the inside faces are flat.

The row of holes along the corner belongs to both legs. Those holes take turns: the first, middle and last go up through the bottom leg, and the other two go in through the upright leg.

## Printing

Print it on the outer face of one leg, the way the file is turned. That leg's holes stand upright and the other leg's lie on their side. Use the file with two brackets if you need a pair.

## Putting it together

Push 2-stud pins into the outer faces, then press the parts you want to join onto the pins that stand out.
