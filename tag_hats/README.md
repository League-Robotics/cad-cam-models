# Tag hats

Plates that carry a printed tag label (AprilTag) on top of a robot or a can.

| Hat | Stays on by | Size | Source | Print |
|---|---|---|---|---|
| `pinned` | 2L pins through its two beams into the robot: it stays on | 71.6 x 55.6 x 7.6 (9 x 7 cells) | `pinned.scad`, draft 2 2026-12-17, not printed | `stl/pinned.stl`, label face down, no supports, ~20 g |
| `hat_nameplate` | lifts off: four Ø5 x 3.6 pegs, 64 x 48 apart (8 x 6 cells), drop into the robot's holes | 71.2 x 57.5 plate, 1.5 thick | Eric's Tinkercad "Hat Nameplate" | `stl/hat_nameplate.stl`, pegs up |
| `can_tag_hat` | lifts off: a ring (58 outside, 54.35 inside, 4.6 deep, a bead near its edge) over the top of a can | 58 x 58 plate, 1 thick | Eric's Tinkercad "Can Tag Hat" | `stl/can_tag_hat.stl`, ring up |

## Pinned tag hat

Two full-width 7-hole beams, pin holes straight through, and between them a 7 x 7 flat half a
unit (4 mm) thick with no holes, flush with the beams' tops (Eric, 2026-12-17), 3.6 clear under
it. The hole rows are 64 apart (8 cells), so it pins onto any plate at columns 1 and 9.

The label face has faint alignment grooves, 0.5 wide and 0.2 deep (one first layer): a centred
square, 53.975 (2 1/8 in) between groove centres both ways, the lines running out to the flat's
edges. It prints turned over, label face on the bed, so that face takes the bed's texture.
`flat = "bottom"` is the first draft, the flat on the robot.

Picture: `views/pinned.png`.

## Rebuild

- `bash tag_hats/make.sh`: the pinned hat's STLs and pictures.
- `uv run tag_hats/import_tinkercad.py`: the two lift-off hats from the OBJ exports in
  `tinkercad/Grippers and Game Pieces/`, and a check that every STL is one closed body.
