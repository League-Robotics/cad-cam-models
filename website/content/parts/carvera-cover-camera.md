---
title: Carvera cover camera
summary: A camera body on a threaded rod, held in a front corner inside the Carvera's cover by a taped-on patch, looking down at the table.
group: machines
weight: 40
repo: carvera
source: https://github.com/Busboombot/carvera-scan/tree/main/design/cover-corners
facts:
  - [Camera, "Arducam 38 × 38 mm board, on the 28 mm holes"]
  - [Rod, "1/4-20, about 28 mm (right) or 31 mm (left)"]
  - [Prints, "Per corner: a patch, a body and a cap"]
hardware:
  - An Arducam 38 × 38 mm camera board and four M2.5 screws
  - Two 1/4-20 heat-set inserts, one for the body and one for the patch
  - A short 1/4-20 threaded rod and a nut to lock it
  - Double-sided foam tape
  - A zip tie for the cable
model:
  axes:
    - [z, "the camera's line of sight; 0 is the back of the plate the board sits on"]
    - [y, "toward the connector slot"]
  pieces:
    - {id: body, label: Camera body, note: "The board screws to the front; the rod screws into the back", color: "#e8c547", move: -1, scad: design/cover-corners/camera_body.scad, set: {part: body}}
    - {id: cap, label: Cap, note: A friction fit over the board, color: "#f29a00", move: 1, scad: design/cover-corners/camera_body.scad, set: {part: cap}}
downloads:
  - {name: camera_body, title: Camera body, set_name: Camera, note: Print 1 per camera, scad: design/cover-corners/camera_body.scad, set: {part: body_print}, color: "#e8c547"}
  - {name: camera_cap, title: Cap, set_name: Camera, note: Print 1 per camera, scad: design/cover-corners/camera_body.scad, set: {part: cap_print}, color: "#f29a00"}
  - {name: corner_patch_right, title: "Corner patch, right", set_name: Corner patches, note: For the front right corner, scad: design/cover-corners/corner_patch.scad, set: {part: print}, color: "#4a7fd0"}
  - {name: corner_patch_left, title: "Corner patch, left", set_name: Corner patches, note: For the front left corner, scad: design/cover-corners/corner_patch.scad, set: {part: print_left}, color: "#4a7fd0"}
---

## How it works

Each front corner inside the Carvera's cover gets a camera up under the top, looking down at the table. There are three prints for each corner.

- **The corner patch** is shaped to the cover's side, top and curved front where they meet, from a 3D scan of the cover. It is taped in with double-sided foam tape, and holds a 1/4-20 insert for a short threaded rod.
- **The camera body** holds the camera board on its front, with a box behind for the connector and the cable's turn. A 1/4-20 insert in its back screws onto the rod.
- **The cap** slides over the board, with a hole for the lens.

The rod points the camera. It is set at an angle that takes in the whole table, and the left and right patches each have their own. The insert's axis is the camera's line of sight, so turning the body on the rod changes which way up the picture is without moving where it looks. A nut on the rod locks it.

The patch is a bigger version of an earlier mount that was glued into the corner and came unstuck. It has about three times that mount's taped area. A loop near its back edge takes a zip tie round the cable.

Only the right corner was scanned. The left patch is its mirror image, and we haven't checked that the left corner really is.

## Printing

The files are already turned the way they print, and none needs supports.

- **Body:** on its side wall.
- **Cap:** front face down.
- **Patches:** top face down.

The bodies and patches have been printed. Since then the board's screw holes were made a little smaller because the screws were loose; that change hasn't been printed yet.

## Putting it together

1. Melt a 1/4-20 insert into the back of the body and another into the patch.
2. Screw the camera board onto the four posts with M2.5 screws, its connector through the slot.
3. Screw the rod into the patch and run the nut onto it.
4. Tape the patch into its corner. The R or L engraved inside its top tells you which corner.
5. Screw the body onto the rod, turn it until the picture is the way up you want, and lock it with the nut.
6. Push the cap on over the board. Tape it if it's loose.
7. Run the cable back along the crease between the side and the top, and tie it to the patch's loop.
