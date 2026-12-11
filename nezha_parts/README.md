# Nezha parts

Models of the parts we build Nezha robots from, collected in one place to lay
out whole robots with (started 2026-12-11). Open [index.html](index.html), the
contact sheet: a picture of each part, its size, and links to its 3D viewer and
STLs.

| Part | Source (where it is modelled) | State |
|---|---|---|
| Nezha brick (Breakout Board V2 + micro:bit) | `tools/nezha_breakout.py` → `scad/models/nezha_breakout_v2.glb` | Envelope caliper-measured, holes from a scan; solid under the micro:bit (2026-12-11) |
| Nezha motor | `scad/models/nezha_motor.stl` | Centred on its box; the shaft is not yet a datum |
| 80 mm wheel hub | `scad/models/wheel_hub_80mm.stl` (downloaded) | As downloaded, moved onto its axis |
| Reflectance sensor (4-channel) | `scad/reflectance_sensor.scad` | From a scan |
| Colour sensor (PlanetX Colour V2.0) | `scad/colour_sensor.scad`, photos in `ref/nezha_parts/` | FIRST DRAFT from photos |

Rebuild everything, or some parts by slug:

    uv run nezha_parts/build.py [nezha_brick nezha_motor wheel_hub_80mm reflectance_sensor colour_sensor]

It writes, per part, `stl/<slug>/<component>.stl` (mm, Z up, the part's own
coordinates, one file per colour), `img/<slug>.png` and `view/<slug>.html` (the
3D viewer, `tools/viewer3d/pack.py`), then `index.html`. To add a part, add an
entry to `PARTS` in `build.py`: its source and its components with colours.
