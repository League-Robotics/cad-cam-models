---
title: Cutebot Pro cage
summary: A LEGO cage around the ELECFREAKS Cutebot Pro. It gives the robot flat pin-hole surfaces on the top, the sides, the front and the back, and a front mount for a ball caster or a gripper.
group: robots
weight: 10
status: draft
source: https://github.com/League-Robotics/cad-cam-models/blob/main/scad/cutebot_cage.scad
facts:
  - [Fits, "ELECFREAKS Cutebot Pro, measured from a 3D scan"]
  - [Prints, "18: 11 designs, 7 of them in left and right pairs"]
  - [Mounts with, "8 M3 screws into the robot's own bosses"]
  - [Joins with, LEGO Technic pins on one 8 mm grid]
hardware:
  - 8 M3 × 6 socket-head screws
  - 85 LEGO friction pins, 2 studs long
  - "A LEGO EV3 ball caster, in place of the robot's own casters"
model:
  iso: [-1.0, 1.35, 0.95]
  axes:
    - [x, "across the robot; +x is its right"]
    - [y, "forward; the front wall is at +y"]
    - [z, "up from the ground"]
  pieces:
    - {id: nose, label: Nose, note: "On the lower deck, screwed to the two front bosses", group: Lower deck, color: "#e67e22", scad: scad/cutebot_cage.scad, set: {part: nose}}
    - {id: lobe_l, label: "Lobe, left", note: "On the front lobe, screwed to its boss", group: Lower deck, color: "#3cb371", scad: scad/cutebot_cage.scad, set: {part: lobe_l}}
    - {id: lobe_r, label: "Lobe, right", group: Lower deck, color: "#3cb371", scad: scad/cutebot_cage.scad, set: {part: lobe_r}}
    - {id: rail_l, label: "Rail, left", note: "On the upper deck, screwed to two bosses", group: Upper deck, color: "#4169e1", scad: scad/cutebot_cage.scad, set: {part: rail_l}}
    - {id: rail_r, label: "Rail, right", group: Upper deck, color: "#4169e1", scad: scad/cutebot_cage.scad, set: {part: rail_r}}
    - {id: wall_l, label: "Wall, left", note: "Stands on the rail and holds up the wheel deck", group: Upper deck, color: "#5dade2", scad: scad/cutebot_cage.scad, set: {part: wall_l}}
    - {id: wall_r, label: "Wall, right", group: Upper deck, color: "#5dade2", scad: scad/cutebot_cage.scad, set: {part: wall_r}}
    - {id: front_l, label: "Front bulkhead, left", note: In front of the wheel, group: Around the wheels, color: "#c0392b", move: 1, scad: scad/cutebot_cage.scad, set: {part: front_l}}
    - {id: front_r, label: "Front bulkhead, right", group: Around the wheels, color: "#c0392b", move: 1, scad: scad/cutebot_cage.scad, set: {part: front_r}}
    - {id: skirt_l, label: "Skirt, left", note: Outside the wheel, group: Around the wheels, color: "#d35400", move: 1, scad: scad/cutebot_cage.scad, set: {part: skirt_l}}
    - {id: skirt_r, label: "Skirt, right", group: Around the wheels, color: "#d35400", move: 1, scad: scad/cutebot_cage.scad, set: {part: skirt_r}}
    - {id: deck_l, label: "Wheel deck, left", note: The big flat top over the wheel, group: Around the wheels, color: "#8e44ad", move: 1, scad: scad/cutebot_cage.scad, set: {part: deck_l}}
    - {id: deck_r, label: "Wheel deck, right", group: Around the wheels, color: "#8e44ad", move: 1, scad: scad/cutebot_cage.scad, set: {part: deck_r}}
    - {id: rear, label: Rear bulkhead, note: The full width behind the robot, group: Around the wheels, color: "#c0392b", move: 1, scad: scad/cutebot_cage.scad, set: {part: rear}}
    - {id: fwall, label: Front wall, note: "The full width; the caster or a gripper pins into its bottom row", group: Front, color: "#a93226", move: 1, scad: scad/cutebot_cage.scad, set: {part: fwall}}
    - {id: fside_l, label: "Front side, left", group: Front, color: "#d35400", move: 1, scad: scad/cutebot_cage.scad, set: {part: fside_l}}
    - {id: fside_r, label: "Front side, right", group: Front, color: "#d35400", move: 1, scad: scad/cutebot_cage.scad, set: {part: fside_r}}
    - {id: fdeck, label: Front deck, note: "With an opening over the micro:bit, so it still lifts out", group: Front, color: "#7d3c98", move: 1, scad: scad/cutebot_cage.scad, set: {part: fdeck}}
    - {id: pins, label: LEGO pins, note: "85, 2 studs long", group: Not printed, bought: true, color: "#222222", scad: scad/cutebot_cage.scad, set: {part: pins}}
    - {id: screws, label: M3 screws, note: "8, 6 mm long", group: Not printed, bought: true, color: "#99aaaa", scad: scad/cutebot_cage.scad, set: {part: screws}}
    - {id: caster, label: EV3 ball caster, note: "LEGO part; model by SquareD, CC BY-SA", group: Not printed, bought: true, move: -1, color: "#7d858d", scad: scad/cutebot_cage.scad, set: {part: caster}}
    - {id: robot, label: Cutebot Pro, note: "A simple stand-in from our scan, not the real shape", group: Not printed, bought: true, mode: ghost, color: "#d8d8d8", scad: scad/cutebot_cage.scad, set: {part: robot}}
downloads:
  - {name: nose, title: Nose, set_name: Lower deck, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_nose}, color: "#e67e22"}
  - {name: lobe_l, title: "Lobe, left", set_name: Lower deck, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_lobe_l}, color: "#3cb371"}
  - {name: lobe_r, title: "Lobe, right", set_name: Lower deck, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_lobe_r}, color: "#3cb371"}
  - {name: rail_l, title: "Rail, left", set_name: Upper deck, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_rail_l}, color: "#4169e1"}
  - {name: rail_r, title: "Rail, right", set_name: Upper deck, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_rail_r}, color: "#4169e1"}
  - {name: wall_l, title: "Wall, left", set_name: Upper deck, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_wall_l}, color: "#5dade2"}
  - {name: wall_r, title: "Wall, right", set_name: Upper deck, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_wall_r}, color: "#5dade2"}
  - {name: front_l, title: "Front bulkhead, left", set_name: Around the wheels, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_front_l}, color: "#c0392b"}
  - {name: front_r, title: "Front bulkhead, right", set_name: Around the wheels, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_front_r}, color: "#c0392b"}
  - {name: skirt_l, title: "Skirt, left", set_name: Around the wheels, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_skirt_l}, color: "#d35400"}
  - {name: skirt_r, title: "Skirt, right", set_name: Around the wheels, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_skirt_r}, color: "#d35400"}
  - {name: deck_l, title: "Wheel deck, left", set_name: Around the wheels, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_deck_l}, color: "#8e44ad"}
  - {name: deck_r, title: "Wheel deck, right", set_name: Around the wheels, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_deck_r}, color: "#8e44ad"}
  - {name: rear, title: Rear bulkhead, set_name: Around the wheels, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_rear}, color: "#c0392b"}
  - {name: fwall, title: Front wall, set_name: Front, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_fwall}, color: "#a93226"}
  - {name: fside_l, title: "Front side, left", set_name: Front, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_fside_l}, color: "#d35400"}
  - {name: fside_r, title: "Front side, right", set_name: Front, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_fside_r}, color: "#d35400"}
  - {name: fdeck, title: Front deck, set_name: Front, note: Print 1, scad: scad/cutebot_cage.scad, set: {part: print_fdeck}, color: "#7d3c98"}
---

## How it works

The cage is a ring of LEGO pin-hole walls around the Cutebot Pro, with flat decks on top. It gives you surfaces to attach things to in every direction: decks over the wheels and in front of the micro:bit, skirts on the sides, a rear bulkhead, and a full-width front wall.

Every boss and hole on the Cutebot Pro sits on one 8 mm grid, and its two decks are two grid units apart. So the whole cage is built on a single 3D grid of LEGO cells, and every piece pins to its neighbours with ordinary 2-stud Technic pins.

Four pieces screw straight onto the robot's own M3 bosses. The nose and the two lobes go on the lower deck, and the two rails go on the upper deck. Each screw sits in a half-height cell, so the screw head is below the top of the piece. Nothing else is built on top of a screw.

The middle of the robot stays open from the upper deck up. You can still change the battery without taking the cage off. The front deck has an opening over the micro:bit, so the micro:bit still lifts out, and the front wall has windows in front of the headlights.

Take the robot's own casters off. A LEGO EV3 ball caster pins into the bottom row of the front wall. The [geared gripper](/gripper/)'s 9 g frame pins into the same row.

This is a draft. It was designed from a 3D scan of the robot, so check the fit on your own robot before you print the whole set.

## Printing

Each file is already turned flat on the bed. Print one of each: 18 prints in all. The left and right pieces are mirror images of each other.

## Putting it together

1. Take off the robot's casters.
2. Screw the nose and the two lobes to the lower deck, and the two rails to the upper deck. A 2.5 mm hex key reaches every screw.
3. Pin the front bulkheads to the lobes, the walls onto the rails, and the skirts between the front and rear bulkheads.
4. Pin the wheel decks on top of the walls, skirts and bulkheads.
5. Pin the front wall to the nose, add the front sides, and pin the front deck on top.
6. Pin the ball caster, or a gripper, into the front wall's bottom row.
