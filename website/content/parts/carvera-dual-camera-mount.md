---
title: Carvera two-camera laser mount
summary: Two USB cameras and a line laser on the Carvera head, all looking straight down, for scanning the bed.
group: machines
weight: 20
repo: carvera
source: https://github.com/Busboombot/carvera-scan/tree/main/design/dual-camera-mount
facts:
  - [Cameras, "2 Arducam OV9281 USB boards, 52 mm apart"]
  - [Laser, "9 mm line laser, halfway between them"]
  - [Fits, "The Carvera head, on the angle's three 6-32 screws"]
  - [Prints, "2, glued together"]
hardware:
  - Two Arducam OV9281 USB cameras (38 × 38 mm boards) and eight M2.5 screws
  - A 9 mm line laser
  - An M3 heat-set insert and an M3 × 20 set screw
  - The three 6-32 screws from the aluminium angle on the head
  - Glue, and zip ties for the cables
model:
  iso: [-1.0, -1.55, 1.05]
  axes:
    - [x, "across the machine; the camera cables leave on the +x side"]
    - [y, "front to back; the front camera is at −y"]
    - [z, "up, along the laser; 0 is the mount's flat top"]
  ends: [Front, Back]
  pieces:
    - {id: mount, label: Mount, note: Holds both cameras and the laser, color: "#e8c547", move: -1, scad: design/dual-camera-mount/laser_cam_mount.scad, set: {part: assembly, show: mount}}
    - {id: bracket, label: Bracket, note: "Screws to the head; glued to the mount's top", color: "#f29a00", move: 1, scad: design/dual-camera-mount/laser_cam_mount.scad, set: {part: assembly, show: bracket}}
    - {id: cameras, label: Cameras, note: Stand-ins for the two boards, group: Not printed, bought: true, move: -1, color: "#3b3e41", scad: design/dual-camera-mount/laser_cam_mount.scad, set: {part: assembly, show: cameras}}
    - {id: laser, label: Line laser, note: A stand-in, group: Not printed, bought: true, move: -1, color: "#232527", scad: design/dual-camera-mount/laser_cam_mount.scad, set: {part: assembly, show: laser}}
downloads:
  - {name: laser_cam_mount, title: Mount, set_name: Mount, note: "Print 1, top face down", scad: design/dual-camera-mount/laser_cam_mount.scad, set: {part: mount_print}, color: "#e8c547"}
  - {name: laser_cam_bracket, title: Bracket, set_name: Mount, note: Print 1, scad: design/dual-camera-mount/laser_cam_mount.scad, set: {part: bracket_print}, color: "#f29a00"}
---

## How it works

This is the camera rig for scanning the bed. A line laser draws a line on the bed and the head sweeps it across. The cameras see the line bend over anything on the bed, and the bend gives the height. With two cameras, one on each side of the laser, a face hidden from one camera is seen by the other, and the pair can also work out depth by comparing their two pictures.

The mount holds both cameras face down in pockets, 52 mm apart and pointing the same way, with the laser in a bore halfway between them. Each board sits on four posts with room behind it for its connector. The boards are turned so their long side runs along the line between them. You turn the laser to set the line, then lock it with an M3 set screw.

The bracket is a copy of the aluminium angle on the head, so it screws on with the same three 6-32 screws. Triangles run from it to the front and back of a pad that is glued along the mount's top. A hole in the pad lines up with the laser bore, so a rod through both holds the parts in line while the glue sets. The front triangle has a hole for the laser's cable and slots for zip ties.

Both parts have been printed. When the notes were written they had not yet been glued, fitted or calibrated. The project also has a newer version with the cameras angled in toward the tool.

## Printing

The files are already turned the way they print, and neither needs supports.

- **Mount:** top face down, so the camera pockets open upward.
- **Bracket:** on the outside face of its two-hole leg, so the triangles lie flat.

## Putting it together

1. Melt the M3 insert into the hole in the side of the mount.
2. Push a rod (or the laser) through the hole in the bracket's pad into the laser bore, and glue the pad to the mount's top.
3. Screw each camera board onto its four posts with M2.5 screws, the cable through the slot.
4. Push the laser into its bore, turn it so the line runs across the line between the cameras, and tighten the set screw.
5. Take the aluminium angle off the head and screw the bracket on in its place.
6. Tie the cables to the bracket's slots. Each camera has its own USB cable; label them and keep each on the same hub port.
