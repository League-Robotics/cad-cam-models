#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["trimesh", "numpy", "scipy", "networkx", "manifold3d"]
# ///
"""Eric's two lift-off tag hats, from their Tinkercad OBJ exports (tinkercad/Grippers and Game Pieces/)
into tag_hats/stl/: each made one solid, centred in x and y, its plate on the bed. Also checks every
STL in tag_hats/stl/ is one closed body.

    uv run tag_hats/import_tinkercad.py
"""
from pathlib import Path
import trimesh

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tinkercad/Grippers and Game Pieces"
OUT = ROOT / "tag_hats/stl"

for name, out in (("Can Tag Hat", "can_tag_hat"), ("Hat Nameplate", "hat_nameplate")):
    whole = trimesh.load(SRC / name / "tinker.obj", force="mesh")
    parts = [b for b in whole.split(only_watertight=False) if b.volume > 1]   # drops a stray sliver
    for b in parts:
        b.merge_vertices(); trimesh.repair.fill_holes(b); trimesh.repair.fix_normals(b)
    m = parts[0] if len(parts) == 1 else trimesh.boolean.union(parts)   # the nameplate's pegs and plate only touch
    c = m.bounds.mean(axis=0)
    m.apply_translation([-c[0], -c[1], -m.bounds[0][2]])
    m.export(OUT / f"{out}.stl")

for f in sorted(OUT.glob("*.stl")):
    m = trimesh.load(f)
    print(f"{f.name:20} {m.extents.round(2)} watertight {m.is_watertight} bodies {m.body_count} {m.volume * 1.24e-3:.1f} g solid PLA")
    assert m.is_watertight and m.body_count == 1, f.name
