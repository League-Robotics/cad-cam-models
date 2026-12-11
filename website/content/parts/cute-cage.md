---
title: Cute Cage
summary: A lighter LEGO cage for the ELECFREAKS Cutebot Pro. A frame at the front, flat pin-hole decks over the wheels, and the battery and micro:bit left open. 13 prints.
group: robots
weight: 15
status: draft
source: https://github.com/League-Robotics/cad-cam-models/blob/main/scad/cute_cage.scad
facts:
  - [Fits, "ELECFREAKS Cutebot Pro"]
  - [Prints, "13: 8 designs, 5 of them printed twice"]
  - [Mounts with, "8 M3 screws into the robot's own bosses and screw holes"]
  - [Joins with, LEGO Technic pins on one 8 mm grid]
hardware:
  - "4 M3 × 6 screws for the lower deck"
  - "4 M3 screws for the upper deck, about 4 mm longer than the robot's own screws there"
  - "32 LEGO friction pins, 2 studs long, and 2 more for the caster"
  - "A LEGO EV3 ball caster, in place of the robot's own casters"
model:
  iso: [-1.0, 1.35, 0.95]
  axes:
    - [x, "across the robot; +x is its right"]
    - [y, "forward; the caster is at +y"]
    - [z, "up from the ground"]
  pieces:
    - {id: nose, label: Nose, note: "On the lower deck, screwed to the two front bosses; the caster pins onto its front", group: Lower deck, color: "#8e6bd6", scad: scad/cute_cage.scad, set: {part: nose}}
    - {id: crossbar, label: Cross bar, note: "Across the lower deck, screwed to the two side bosses; carries the corner posts", group: Lower deck, color: "#8e6bd6", scad: scad/cute_cage.scad, set: {part: crossbar}}
    - {id: side_l, label: "Side frame, left", note: "Ahead of the wheel; its front column is the corner post", group: Front, color: "#8e6bd6", scad: scad/cute_cage.scad, set: {part: side_l}}
    - {id: side_r, label: "Side frame, right", group: Front, color: "#8e6bd6", scad: scad/cute_cage.scad, set: {part: side_r}}
    - {id: fbar, label: Front bar, note: In front of the micro:bit, between the corner posts, group: Front, color: "#f29a00", move: 1, scad: scad/cute_cage.scad, set: {part: fbar}}
    - {id: riser_l, label: "Riser, left", note: "On the upper deck, screwed down; holds up the beam", group: Top, color: "#e07b39", scad: scad/cute_cage.scad, set: {part: riser_l}}
    - {id: riser_r, label: "Riser, right", group: Top, color: "#e07b39", scad: scad/cute_cage.scad, set: {part: riser_r}}
    - {id: rail_l, label: "Side rail, left", group: Top, color: "#7a5cc4", move: 1, scad: scad/cute_cage.scad, set: {part: rail_l}}
    - {id: rail_r, label: "Side rail, right", group: Top, color: "#7a5cc4", move: 1, scad: scad/cute_cage.scad, set: {part: rail_r}}
    - {id: plate_l, label: "Plate, left", note: Over the wheel, group: Top, color: "#f29a00", move: 1, scad: scad/cute_cage.scad, set: {part: plate_l}}
    - {id: plate_r, label: "Plate, right", group: Top, color: "#f29a00", move: 1, scad: scad/cute_cage.scad, set: {part: plate_r}}
    - {id: beam_l, label: "Beam, left", note: Beside the battery, group: Top, color: "#e8a33a", move: 1, scad: scad/cute_cage.scad, set: {part: beam_l}}
    - {id: beam_r, label: "Beam, right", group: Top, color: "#e8a33a", move: 1, scad: scad/cute_cage.scad, set: {part: beam_r}}
    - {id: pins, label: LEGO pins, note: "32, 2 studs long", group: Not printed, bought: true, color: "#222222", scad: scad/cute_cage.scad, set: {part: pins}}
    - {id: screws, label: M3 screws, note: "8", group: Not printed, bought: true, color: "#99aaaa", scad: scad/cute_cage.scad, set: {part: screws}}
    - {id: caster, label: EV3 ball caster, note: "LEGO part; model by SquareD, CC BY-SA", group: Not printed, bought: true, move: -1, color: "#7d858d", scad: scad/cute_cage.scad, set: {part: caster}}
    - {id: robot, label: Cutebot Pro, note: "A simple stand-in from our scan, not the real shape", group: Not printed, bought: true, mode: ghost, color: "#d8d8d8", scad: scad/cute_cage.scad, set: {part: robot}}
downloads:
  - {name: nose, title: Nose, set_name: Lower deck, note: Print 1, scad: scad/cute_cage.scad, set: {part: print_nose}, color: "#8e6bd6"}
  - {name: crossbar, title: Cross bar, set_name: Lower deck, note: Print 1, scad: scad/cute_cage.scad, set: {part: print_crossbar}, color: "#8e6bd6"}
  - {name: side, title: Side frame, set_name: Front, note: "Print 2, one for each side", scad: scad/cute_cage.scad, set: {part: print_side_l}, color: "#8e6bd6"}
  - {name: fbar, title: Front bar, set_name: Front, note: Print 1, scad: scad/cute_cage.scad, set: {part: print_fbar}, color: "#f29a00"}
  - {name: riser, title: Riser, set_name: Top, note: Print 2, scad: scad/cute_cage.scad, set: {part: print_riser_l}, color: "#e07b39"}
  - {name: rail, title: Side rail, set_name: Top, note: Print 2, scad: scad/cute_cage.scad, set: {part: print_rail_l}, color: "#7a5cc4"}
  - {name: plate, title: Plate, set_name: Top, note: Print 2, scad: scad/cute_cage.scad, set: {part: print_plate_l}, color: "#f29a00"}
  - {name: beam, title: Beam, set_name: Top, note: Print 2, scad: scad/cute_cage.scad, set: {part: print_beam_l}, color: "#e8a33a"}
---

## How it works

The Cute Cage is a lighter version of the [Cutebot Pro cage](/cutebot-pro-cage/). It has a frame around the front of the robot and a flat deck of pin holes over each wheel. The battery and the micro:bit stay open, so you can change the battery and pull out the micro:bit without taking anything off.

Like the bigger cage, it is built on the Cutebot Pro's own 8 mm grid. Every boss and hole on the robot lines up with LEGO pin holes, so every piece pins to its neighbours with ordinary 2-stud Technic pins.

Four pieces screw to the robot:

- The **nose** and the **cross bar** go on the lower deck, on the robot's four bosses.
- The two **risers** go on the upper deck. They use the places of the robot's own screws at the corners of the upper deck. Take out the robot's screws and use longer ones through the risers.

The **side frames** stand on the ends of the cross bar, one ahead of each wheel. The **front bar** spans between them, in front of the micro:bit. On top, each side has a **side rail**, a **plate** and a **beam**, pinned side by side. The rail sits on the side frame and the beam sits on the riser's posts.

Take the robot's own casters off. A LEGO EV3 ball caster pins onto the front of the nose.

The top layer clears the tyres by less than a millimetre. This model was made from photos of the first printed cage, so check the fit on your own robot before you print the whole set.

## Printing

Each file is already turned flat on the bed. Print one nose, one cross bar and one front bar, and two of each of the others. The left and right pieces are the same print.

## Putting it together

1. Take off the robot's casters.
2. Screw the nose and the cross bar to the lower deck.
3. Take out the four screws at the corners of the upper deck. Screw the risers down in their place.
4. Pin a side frame onto each end of the cross bar.
5. Pin the side rails onto the side frames, and the front bar between the corner posts and the rails.
6. Pin each beam onto its riser's posts. Then pin the plate between the beam and the side rail.
7. Pin the ball caster onto the front of the nose.
