#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "trimesh"]
# ///
"""Build the Nezha robot models: each robot's components as STLs, a picture, a 3D viewer, and the index.

    uv run robots/build.py [SLUG ...]

Needs the parts collection first (uv run nezha_parts/build.py): the robots import its STLs.
For each robot in ROBOTS: stl/<slug>/<component>.stl (robot coordinates, mm), img/<slug>.png,
view/<slug>.html; then index.html. A robot built partly from another design (gripper/two_plate.scad)
has that design's pieces exported first into src/.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
spec = importlib.util.spec_from_file_location("parts_build", ROOT / "nezha_parts" / "build.py")
pb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pb)

AXES = [["x", "across; 0 the plates' centre column"], ["y", "back from the plates' front edge"],
        ["z", "up; 0 the bottom of the bottom plate's cell, the ground at −24.6"]]
YELLOW, PLATE2 = "#f2c40f", "#e8b90c"

MOTORS = ("Motors", [("motor_body", "#f2f2ee", "Motor boxes", "Two Nezha motors between the plates"),
                     ("motor_output", "#e0201b", "Outputs", "The red discs, out the sides"),
                     ("motor_socket", "#a5a8ac", "Motor sockets", "")])


def wheels(colour):
    return ("Wheels", [("wheel_hub", colour, "Hubs", "80 mm hub, the red disc inside its cup"), ("wheel_rim", colour, "Rims", ""),
                       ("wheel_tyre", "#1b1b1d", "Tyres", "O-ring in the rim's groove"),
                       ("wheel_pins", "#2a2a2a", "Hub pins", "2L, in through the hub's floor into the disc")])


BRICK = ("Brick", [("brick_case_top", "#f2f2ee", "Brick top", ""), ("brick_case_base", "#4a4b50", "Brick base", ""),
                   ("brick_sockets", "#9ea2a8", "Brick sockets", ""), ("brick_socket_marks", "#d0502a", "Socket marks", ""),
                   ("brick_microbit", "#202024", "micro:bit", ""), ("brick_microbit_parts", "#c9b98f", "micro:bit LEDs and buttons", "")])

ROBOTS = [
    {
        "slug": "classic", "name": "Classic",
        "what": "Two plates, motors between them, reflectance sensor and ball caster in front",
        "file": HERE / "classic.scad",
        "source": "robots/classic.scad (photos: ref/nezha_parts/20261211-103548..103618)",
        "status": "FIRST DRAFT, 2026-12-11", "q": 0.005,
        "axes": AXES, "ends": ["Left", "Right"],
        "groups": [
            ("Chassis", [("top_plate", YELLOW, "Top plate", "11 × 19"), ("bottom_plate", PLATE2, "Bottom plate", "11 × 19"),
                         ("spacers", YELLOW, "Corner spacers", "Round 3L connectors at the back corners")]),
            MOTORS, wheels("#f07a1a"), BRICK,
            ("Front", [("rs_pcb", "#00bfff", "Reflectance sensor", "Back up on the bottom plate, out ahead"),
                       ("rs_brackets", "#f2f2ee", "Sensor brackets", ""), ("rs_back_parts", "#4169e1", "Sensor socket", ""),
                       ("rs_sensors", "#222222", "Sensor cans", ""),
                       ("caster_bar", YELLOW, "Caster drop plate", "Printed (3d.busboom.org/caster-drop-plate): on long pins in the plate's front-edge holes, ahead of the sensor"),
                       ("bar_pins", "#ff8a1c", "Bar pins", "Long orange pins: the drop plate 14 ahead of the plate"), ("caster", "#5a5f66", "Ball caster", "EV3")]),
        ],
    },
    {
        "slug": "gripper", "name": "Gripper",
        "what": "The classic chassis with the 9 g servo gripper and ring jaws on the front",
        "file": HERE / "gripper.scad",
        "source": "robots/gripper.scad + gripper/two_plate.scad (photos: ref/nezha_parts/20261211-103703..103724)",
        "status": "FIRST DRAFT, 2026-12-11", "q": 0.005,
        "axes": AXES, "ends": ["Left", "Right"],
        "two_plate": {"dir": "two_plate", "args": ["-D", 'ext="can"', "-D", 'stance="level"', "-D", 'sensor_mount="top"'],
                      "comps": ["bottom_plate", "top_plate", "block", "frame", "servo", "spline_arm", "idler_arm", "left_ext",
                                "right_ext", "axle", "post", "caster", "pins", "pcb", "brackets", "back_parts", "sensors"]},
        "groups": [
            ("Chassis", [("top_plate", YELLOW, "Top plate", "11 × 19"),
                         ("bottom_plate", PLATE2, "Bottom plate", "11 × 19, pockets for the sensor's cans")]),
            MOTORS, wheels("#c8202a"), BRICK,
            ("Gripper", [("frame", "#8e5bd6", "Servo frame", "Printed (gripper/)"), ("block", "#8e5bd6", "Mount block", "Printed, between the plates"),
                         ("servo", "#3a3d42", "9 g servo", ""), ("spline_arm", "#c8202a", "Driven arm", ""),
                         ("idler_arm", "#c8202a", "Idler arm", ""), ("left_ext", "#f39a2b", "Left jaw", "Can ring"),
                         ("right_ext", "#f39a2b", "Right jaw", "Can ring"), ("axle", "#1b1b1d", "Idler axle", ""),
                         ("post", "#8e5bd6", "Caster post", "Printed"), ("caster", "#5a5f66", "Ball caster", "EV3"),
                         ("pins", "#3a3d42", "Pins", "2L")]),
            ("Sensor", [("pcb", "#00bfff", "Reflectance sensor", "On the bottom plate"), ("brackets", "#f2f2ee", "Sensor brackets", ""),
                        ("back_parts", "#4169e1", "Sensor socket", ""), ("sensors", "#222222", "Sensor cans", "")]),
        ],
    },
    {
        "slug": "portal", "name": "Portal",
        "what": "Student design: two-panel chassis, the brick under two printed supports, cube paddle gripper",
        "file": HERE / "portal.scad",
        "source": "robots/portal.scad + gripper/two_plate.scad (photos: ref/nezha_parts/20261211-103627..103651)",
        "status": "FIRST DRAFT, 2026-12-11", "q": 0.005,
        "axes": AXES, "ends": ["Left", "Right"],
        "two_plate": {"dir": "two_plate_cube", "args": ["-D", 'ext="cube"', "-D", 'stance="level"', "-D", 'sensor_mount="top"'],
                      "comps": ["block", "frame", "servo", "spline_arm", "idler_arm", "left_ext", "right_ext", "axle"]},
        "groups": [
            ("Chassis", [("deck", "#2456d6", "Deck", "11 × 12 (blue beams in the robot)"),
                         ("bottom_panel", "#8e5bd6", "Bottom panel", "9 × 12"),
                         ("supports", "#2456d6", "Supports", "Two printed U frames over the brick, feet pinned into the deck")]),
            ("Motors", MOTORS[1]), wheels("#8e5bd6"), BRICK,
            ("Gripper", [("block", "#3ad16b", "Mount block", "Printed"), ("frame", "#3ad16b", "Servo frame", "Printed"),
                         ("servo", "#3a3d42", "9 g servo", ""), ("spline_arm", "#3ad16b", "Driven arm", ""),
                         ("idler_arm", "#3ad16b", "Idler arm", ""), ("left_ext", "#2456d6", "Left paddle", "Cube paddle"),
                         ("right_ext", "#2456d6", "Right paddle", "Cube paddle"), ("axle", "#1b1b1d", "Idler axle", "")]),
            ("Back", [("caster_bar", "#2456d6", "Caster bar", "Printed"), ("bar_pins", "#1b1b1d", "Bar pins", "2L"),
                      ("caster", "#5a5f66", "Ball caster", "EV3")]),
        ],
    },
]


def export(r, out):
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.stl"):
        old.unlink()
    if "two_plate" in r:
        tp = r["two_plate"]
        src = HERE / "src" / tp["dir"]
        src.mkdir(parents=True, exist_ok=True)
        for c in tp["comps"]:
            pb.run([pb.OPENSCAD, "-o", src / f"{c}.stl", "--export-format", "binstl", *tp["args"], "-D", f'show="{c}"',
                    ROOT / "gripper" / "two_plate.scad"])
    for n in [c[0] for c in pb.components(r)]:
        pb.run([pb.OPENSCAD, "-o", out / f"{n}.stl", "--export-format", "binstl", "-D", f'show="{n}"', r["file"]])
        print(f"  {r['slug']}/{n}")


SHEET_TITLE = "Nezha robots"


def main():
    want = set(sys.argv[1:])
    cards = []
    for r in ROBOTS:
        stl_dir = HERE / "stl" / r["slug"]
        if not want or r["slug"] in want:
            export(r, stl_dir)
            pb.render(r, stl_dir, HERE / "img" / f"{r['slug']}.png")
            pb.viewer(r, stl_dir, HERE / "view" / f"{r['slug']}.html", None)
        lo, hi = pb.bounds(stl_dir, [c[0] for c in pb.components(r)])
        size = " × ".join(f"{d:.0f}" for d in hi - lo) + " mm"
        print(f"{r['slug']}: {size}")
        cards.append(pb.CARD.format(size=size, draft=" draft" if "DRAFT" in r["status"] else "", **r))
    import datetime
    html = pb.SHEET.format(cards="\n".join(cards), count=len(ROBOTS), date=datetime.date.today().isoformat())
    html = html.replace("<title>Nezha parts</title>", f"<title>{SHEET_TITLE}</title>").replace(
        "<h1>Nezha parts</h1>", f"<h1>{SHEET_TITLE}</h1>").replace(
        "The parts we build robots from, each modelled to size with its LEGO holes on the 8 mm grid.",
        "Robots assembled from the Nezha parts (<a href=\"../nezha_parts/index.html\">the parts</a>).").replace(
        f"{len(ROBOTS)} parts", f"{len(ROBOTS)} robots")
    (HERE / "index.html").write_text(html)
    print(f"wrote {HERE / 'index.html'}")


if __name__ == "__main__":
    main()
