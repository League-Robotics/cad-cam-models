---
title: Projector lamp display stand
summary: A stand and protective cage for showing off an old projector lamp. Three prints and three M3 screws.
group: electronics
weight: 40
status: draft
source: https://github.com/League-Robotics/cad-cam-models/blob/main/scad/bulb_holder.scad
facts:
  - [Holds, "A projector lamp: a 38 mm (1.5 in) glass tube on a flanged base"]
  - [Base, 110 mm across]
  - [Prints, "3: a body, an inner base, a flange cap"]
hardware:
  - 3 M3 × 35 cap screws
  - 3 M3 heat-set inserts
model:
  axes:
    - [x, "across; 0 the lamp's axis"]
    - [y, "the flange's tab at +y"]
    - [z, "up; 0 the table"]
  pieces:
    - {id: body, label: Body, note: "The disc, the boss in its middle and the cage on top, one print", color: "#e8c547", move: 1, scad: scad/bulb_holder.scad, set: {part: assembly, show: body}}
    - {id: inner, label: Inner base, note: "Holds the lamp's base; the flange lies in a recess on top", color: "#f29a00", move: -1, scad: scad/bulb_holder.scad, set: {part: assembly, show: inner}}
    - {id: cap, label: Flange cap, note: "A ring that slips over the glass and clamps the flange", color: "#4a7fd0", scad: scad/bulb_holder.scad, set: {part: assembly, show: cap}}
    - {id: screws, label: M3 × 35 screws, group: Not printed, bought: true, move: -1, color: "#6f767d", scad: scad/bulb_holder.scad, set: {part: assembly, show: screws}}
    - {id: lamp_base, label: "Lamp: brass base", note: Our model of the lamp, group: Lamp, bought: true, color: "#b08d3c", scad: scad/bulb_holder.scad, set: {part: assembly, show: lamp_base}}
    - {id: lamp_flange, label: "Lamp: flange and tab", group: Lamp, bought: true, color: "#e0b64a", scad: scad/bulb_holder.scad, set: {part: assembly, show: lamp_flange}}
    - {id: lamp_coating, label: "Lamp: coating", group: Lamp, bought: true, color: "#1c1c1e", scad: scad/bulb_holder.scad, set: {part: assembly, show: lamp_coating}}
    - {id: lamp_inside, label: "Lamp: inside", group: Lamp, bought: true, color: "#8a8f96", scad: scad/bulb_holder.scad, set: {part: assembly, show: lamp_inside}}
    - {id: lamp_glass, label: "Lamp: glass", group: Lamp, bought: true, mode: ghost, color: "#9fd3e6", scad: scad/bulb_holder.scad, set: {part: assembly, show: lamp_glass}}
downloads:
  - {name: lamp_stand_body, title: Body, note: Print 1, scad: scad/bulb_holder.scad, set: {part: body}, color: "#e8c547"}
  - {name: lamp_stand_inner_base, title: Inner base, note: Print 1, scad: scad/bulb_holder.scad, set: {part: print_inner}, color: "#f29a00"}
  - {name: lamp_stand_flange_cap, title: Flange cap, note: Print 1, scad: scad/bulb_holder.scad, set: {part: print_cap}, color: "#4a7fd0"}
---

This is the fourth draft of the design. It is built round one lamp we measured with calipers, so a different lamp would need its sizes changed in the source.

## How it works

The lamp stands in the inner base, a plain cylinder with a loose hole for the brass base and a round recess on top for the flange. The recess is a little shallower than the flange is thick, so the flange cap above it presses on the flange. The cap is a flat ring with a hole just big enough to slip down over the glass and a slot for the flange's bent-up tab.

That stack goes up into the body from underneath. Near its top the hole in the body narrows on a 45° cone, and the cap's chamfered edge seats on it. Three screws from underneath go through the inner base and the cap into inserts in the body and clamp everything together.

The cage on top touches nothing. It is a bumper for the glass. Its six bars lean in at 60° from level and join in a ring through pointed arches, so no part of it starts in mid-air.

## Printing

Each file is already turned the way it should print, so don't rotate it. Print one of each. The cone inside the body and the cage's bars are angled so the body prints without supports.

## Putting it together

1. Set three M3 heat-set inserts into the holes in the top of the body's boss.
2. Stand the lamp in the inner base, with the flange in the recess.
3. Slip the flange cap down over the glass onto the flange, with the tab through its slot.
4. Push the stack up into the body from underneath, until the cap seats on the cone.
5. Screw three M3 × 35 screws up from underneath through the inner base and the cap into the inserts.
