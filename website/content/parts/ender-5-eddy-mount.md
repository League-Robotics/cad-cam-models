---
title: Ender 5 probe mount
summary: Holds a BTT Eddy bed probe on the Ender 5 carriage block, on slots so its height can be set.
group: machines
weight: 90
repo: ender
facts:
  - [Fits, "the carriage block from the Ender 5 pencil holder"]
  - [Holds, "a BTT Eddy Duo bed probe"]
  - [Height, "set anywhere in 20 mm of slot"]
  - [Prints, "2: carriage block, probe mount"]
hardware:
  - BTT Eddy Duo
  - 2 M3 cap screws and 2 M3 nuts, for the probe
  - 3 M4 button-head screws, 10 long, into the block's inserts
  - "For the carriage block: 3 M4 heat-set inserts and 4 M3 × 12 cap screws"
model:
  iso: [-1.0, -1.5, 0.8]
  axes:
    - [x, "right as you face the printer; 0 is the carriage plate's centre line"]
    - [y, "away from you; 0 is the carriage plate's front face"]
    - [z, "up; 0 is the bottom of the carriage plate's lower tab"]
  pieces:
    - {id: mount, label: Probe mount, note: "Two slots with 20 mm of travel; nut channels on the back", color: "#e8c547", move: -1, scad: design/eddy-mount/eddy_mount.scad, set: {part: assembly, show: mount}}
    - {id: block, label: Carriage block, note: "Bolts to the carriage plate; three M4 inserts in front", color: "#e2dccf", move: 1, scad: design/eddy-mount/eddy_mount.scad, set: {part: assembly, show: block}}
    - {id: eddy, label: Eddy probe, note: "A stand-in box, 19 × 35 × 10", group: Not printed, bought: true, move: -2, color: "#3b3e41", scad: design/eddy-mount/eddy_mount.scad, set: {part: assembly, show: eddy}}
    - {id: m3_screws, label: M3 cap screws, group: Not printed, bought: true, move: -2, color: "#8a9199", scad: design/eddy-mount/eddy_mount.scad, set: {part: assembly, show: m3_screws}}
    - {id: m3_nuts, label: M3 nuts, note: In the channels on the back, group: Not printed, bought: true, color: "#5b6168", scad: design/eddy-mount/eddy_mount.scad, set: {part: assembly, show: m3_nuts}}
    - {id: m4_screws, label: M4 button heads, group: Not printed, bought: true, move: -1, color: "#232527", scad: design/eddy-mount/eddy_mount.scad, set: {part: assembly, show: m4_screws}}
    - {id: plate, label: X carriage plate, note: "The printer's own; model from Printables 1329482 by Kotlin, CC BY 4.0", group: Not printed, bought: true, mode: ghost, move: 2, color: "#aab3bb", scad: design/eddy-mount/eddy_mount.scad, set: {part: assembly, show: plate}}
downloads:
  - {name: eddy_mount, title: Probe mount, set_name: Probe mount, note: Print 1; flat on its back, stl: design/out/eddy_mount_print.stl, color: "#e8c547"}
  - {name: carriage_block, title: Carriage block, set_name: Carriage block, note: "Print 1; front face down. Skip it if you have the pencil holder's", stl: design/out/carriage_block_print.stl, color: "#e2dccf"}
---

## How it works

This is the back plate from the Ender 5 pencil holder, changed to carry a BTT Eddy Duo, a bed probe that senses the bed by eddy currents. It bolts to the same carriage block, in place of the pencil holder.

The plate's lower end has two upright slots. Two M3 screws go through the probe and the slots into nuts behind. The nuts ride in channels in the back of the plate, so they can't turn, and the probe can be set anywhere in 20 mm of travel.

The travel is there because of how the Ender 5 homes Z: it raises the bed to a switch. A probe hanging too low would hit the bed first. Set it just above the bed when Z is homed.

The probe's hole spacing (10.4 mm) and the height of its holes were measured. Its body in the model is only a stand-in.

## Printing

Both files are already turned the way they should print, and neither needs supports. The mount prints flat on its back, with the pad up; the nut channels open onto the bed. The first one took 10.6 g of PLA. The carriage block prints front face down.

## Putting it together

1. If the carriage block isn't on the printer yet, melt its three M4 inserts in from the front and screw it to the carriage plate with four M3 × 12 cap screws.
2. Put the two M3 screws through the probe and the slots, and start the nuts in the channels on the back.
3. Bolt the mount to the block's inserts with three M4 × 10 button-head screws.
4. Home Z, slide the probe down until it is just above the bed, and tighten the screws.

The screws must reach past the nuts but not poke out of the back, or they drag on the carriage block. Their length is the probe's thickness plus 6.4 to 10 mm.
