---
title: Ender 5 pencil holder
summary: Turns an Ender 5 printer into a drawing machine. A block on the carriage, and a rubber-band pencil holder on that.
group: machines
weight: 80
repo: ender
facts:
  - [Fits, "Ender 5 X carriage, with the hotend, fans and extruder off"]
  - [Holds, "a 7.15 mm pencil, or a 10.5 mm pen in the pen version"]
  - [Prints, "4: carriage block, back plate, guide, pencil block"]
hardware:
  - 4 M3 × 12 cap screws, block to carriage plate
  - 3 M4 heat-set inserts
  - 3 M4 button-head screws, 10 or 12 long
  - 2 rubber bands
  - Glue, for the guide
  - "Pen version: one M3 × 16 cap screw, only if the clamp is loose"
model:
  iso: [-1.0, -1.5, 0.8]
  axes:
    - [x, "right as you face the printer; 0 is the carriage plate's centre line"]
    - [y, "away from you; 0 is the carriage plate's front face"]
    - [z, "up; 0 is the bottom of the carriage plate's lower tab"]
  pieces:
    - {id: back_plate, label: Back plate, note: "Bolts to the block; a key locates the guide", color: "#e8c547", move: -1, scad: design/pen-holder/pen_holder.scad, set: {part: assembly, show: back_plate}}
    - {id: guide, label: Guide, note: "The pencil slides in it; glued to the back plate", color: "#f29a00", move: -1, scad: design/pen-holder/pen_holder.scad, set: {part: assembly, show: guide}}
    - {id: pencil_block, label: Pencil block, note: "The pencil wedges in it; rests on the guide", color: "#4a7fd0", move: -1, scad: design/pen-holder/pen_holder.scad, set: {part: assembly, show: pencil_block}}
    - {id: block, label: Carriage block, note: "Bolts to the carriage plate; three M4 inserts in front", color: "#e2dccf", move: 1, scad: design/pen-holder/pen_holder.scad, set: {part: assembly, show: block}}
    - {id: pencil, label: Pencil, group: Not printed, bought: true, color: "#3cb371", scad: design/pen-holder/pen_holder.scad, set: {part: assembly, show: pencil}}
    - {id: bands, label: Rubber bands, note: One each side, group: Not printed, bought: true, mode: "off", color: "#9b6bc4", scad: design/pen-holder/pen_holder.scad, set: {part: assembly, show: bands}}
    - {id: m4_screws, label: M4 button heads, group: Not printed, bought: true, color: "#3b3e41", scad: design/pen-holder/pen_holder.scad, set: {part: assembly, show: m4_screws}}
    - {id: plate, label: X carriage plate, note: "The printer's own; model from Printables 1329482 by Kotlin, CC BY 4.0", group: Not printed, bought: true, mode: ghost, move: 2, color: "#aab3bb", scad: design/pen-holder/pen_holder.scad, set: {part: assembly, show: plate}}
downloads:
  - {name: carriage_block, title: Carriage block, set_name: Carriage block, note: Print 1; front face down, stl: design/out/carriage_block_print.stl, color: "#e2dccf"}
  - {name: pencil_back_plate, title: Back plate, set_name: Pencil holder, note: Print 1; flat, scad: design/pen-holder/pen_holder.scad, set: {part: print_back_plate}, color: "#e8c547"}
  - {name: pencil_guide, title: Guide, set_name: Pencil holder, note: Print 1; upright, scad: design/pen-holder/pen_holder.scad, set: {part: print_guide}, color: "#f29a00"}
  - {name: pencil_block, title: Pencil block, set_name: Pencil holder, note: Print 1; upright, scad: design/pen-holder/pen_holder.scad, set: {part: print_pencil_block}, color: "#4a7fd0"}
  - {name: pencil_holder_plate, title: All three on one plate, set_name: Pencil holder, note: Print 1 instead of the three above, stl: design/out/pen_holder_print.stl, color: "#e8c547"}
  - {name: pen_back_plate, title: Back plate, set_name: Pen holder, note: Print 1; flat, scad: design/pen-holder/pen_holder.scad, set: {part: print_back_plate, tool: pen}, color: "#e8c547"}
  - {name: pen_guide, title: Guide, set_name: Pen holder, note: "Print 1; upright; 11 mm bore", scad: design/pen-holder/pen_holder.scad, set: {part: print_guide, tool: pen}, color: "#f29a00"}
  - {name: pen_clamp, title: Pen clamp, set_name: Pen holder, note: "Print 1; upright; 10.8 mm bore", scad: design/pen-holder/pen_holder.scad, set: {part: print_pencil_block, tool: pen}, color: "#4a7fd0"}
---

## How it works

With the hotend, fans and extruder taken off, an Ender 5 is a good motion platform for other tools. The carriage block bolts to the printer's X carriage plate with four M3 screws, in the holes that held the hotend. Its front has three M4 heat-set inserts for tools, and this pencil holder is the first one.

The pencil wedges into a small pencil block, and slides through a guide below it. The pencil block sits on top of the guide, which stops the pencil dropping too far. A rubber band on each side runs from an ear on the pencil block down to an ear on the guide. When the tip touches the paper, the pencil rides up, the block lifts off the guide, and the bands pull it back down.

The pen version is the same holder for a 10.5 mm pen. The guide has a bigger bore, and a split clamp takes the place of the pencil block. An M3 screw across the split tightens it, if it needs it.

The carriage block's numbers come from a community model of the stock carriage plate, not from measuring one. Check the hole spacing on yours before you print.

## Printing

Every file is already turned the way it should print, and none need supports. The back plate prints flat. The guide and the pencil block print upright, so their bores come out round and their ears sit on the bed. The three pencil parts also come together on one plate.

The carriage block prints front face down. The insert holes open on that face, and are a guess for a common M4 × 8.1 insert, so check them against yours.

## Putting it together

1. Melt the three M4 inserts into the carriage block from the front.
2. Screw the block to the carriage plate with four M3 × 12 cap screws, from the front.
3. Glue the guide to the back plate, with the key in the slot.
4. Bolt the back plate to the block's inserts with three M4 button-head screws.
5. Push the pencil through the pencil block and the guide, and hook a rubber band over the ears on each side.

The Ender 5 homes Z by raising the bed to a switch. If the pencil tip is lower than the old nozzle was, the bed reaches the pencil first, so set the tip height or a Z offset before you home.
