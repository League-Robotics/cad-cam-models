---
title: Carvera dust-bay plate
summary: A flat plate that slides into the Carvera's dust-bin bay in place of the bin, to hang a Raspberry Pi under the filter.
group: machines
weight: 50
repo: carvera
source: https://github.com/Busboombot/carvera-scan/blob/main/design/dust-bay-plate/dust_bay_plate.scad
facts:
  - [Replaces, "The Carvera's clear dust bin"]
  - [Size, "80.5 mm across the ridges, 168 mm long"]
  - [Prints, 1 plate]
model:
  axes:
    - [x, "across the bay"]
    - [y, "from the handle end (0) to the end that goes in first"]
    - [z, "up; 0 is the plate's top face"]
  ends: [Handle end, Back]
  pieces:
    - {id: plate, label: Plate, note: The side ridges run in the bay like the bin's, color: "#e8c547", scad: design/dust-bay-plate/dust_bay_plate.scad, set: {part: plate}}
downloads:
  - {name: dust_bay_plate, title: Plate, set_name: Plate, note: "Print 1, top face down, with a brim", scad: design/dust-bay-plate/dust_bay_plate.scad, set: {part: print}, color: "#e8c547"}
---

## How it works

The Carvera's dust bin slides into a bay under the filter on two ridges along its sides. Near the handle end the ridges get deeper in an S-curve, so pushing the bin home lifts it up against the filter. This plate copies those ridges on a flat 3 mm slab, so it slides into the bay and locks the way the bin does. A Raspberry Pi case is meant to bolt upside down under it, with holes drilled to suit the case.

It is a work in progress. The previous version didn't mate or lock in the bay, so the ridges were made 1 mm deeper along their whole length. That version has been printed, but the notes don't yet say whether it locks. The shape of the S-curve is a guess.

## Printing

Print it top face down, the way the file is turned, so the deep ends of the ridges build up from the bed with no overhang. Use a 5 mm brim.

## Putting it together

1. Take the dust bin out.
2. Drill holes to suit your Pi case and bolt the case upside down under the plate.
3. Slide the plate into the bay, the end without the deep ridges first, and push it home.
