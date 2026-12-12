#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "trimesh"]
# ///
"""One-file 3D models of a robot, from the part STLs build.py writes.

    uv run cutebots/assemble.py [pro] [cutebot]

  model/<robot>.3mf   one object per part, coloured (slicers, Fusion 360, Windows 3D Viewer)
  model/<robot>.glb   the same as a coloured glTF scene (Blender, three.js, web viewers)
  model/<robot>.stl   everything in one uncoloured mesh

Units mm, robot frame (see the .scad). The scan surface is left out. Run build.py first.
"""
import sys
import zipfile
from pathlib import Path

import numpy as np
import trimesh

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import HERE, ROBOTS, colours  # noqa: E402


def three_mf(parts, out):
    mats = "".join(f'<base name="{n}" displaycolor="{c.upper()}FF"/>' for n, (_, c) in parts.items())
    objs, items = [], []
    for i, (name, (m, _)) in enumerate(parts.items(), start=1):
        v = "".join(f'<vertex x="{a:.4f}" y="{b:.4f}" z="{c:.4f}"/>' for a, b, c in m.vertices)
        t = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in m.faces)
        objs.append(f'<object id="{i + 1}" name="{name}" type="model" pid="1" pindex="{i - 1}">'
                    f'<mesh><vertices>{v}</vertices><triangles>{t}</triangles></mesh></object>')
        items.append(f'<item objectid="{i + 1}"/>')
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<model unit="millimeter" xml:lang="en-US" '
             'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
             f'<resources><basematerials id="1">{mats}</basematerials>{"".join(objs)}</resources>'
             f'<build>{"".join(items)}</build></model>')
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",
                   '<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr("_rels/.rels",
                   '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Target="/3D/3dmodel.model" Id="rel0" '
                   'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr("3D/3dmodel.model", model)


def assemble(robot):
    cols = colours(ROBOTS[robot]["scad"])
    src = HERE / "stl" / robot
    parts = {}
    for name, c in cols.items():
        m = trimesh.load_mesh(src / f"{name}.stl")
        if len(m.faces):
            parts[name] = (m, c)
    out = HERE / "model"
    out.mkdir(exist_ok=True)
    three_mf(parts, out / f"{robot}.3mf")
    scene = trimesh.Scene()
    for name, (m, c) in parts.items():
        g = m.copy()
        rgb = [int(c[k:k + 2], 16) for k in (1, 3, 5)]
        g.visual = trimesh.visual.ColorVisuals(g, face_colors=np.tile(rgb + [255], (len(g.faces), 1)))
        scene.add_geometry(g, node_name=name, geom_name=name)
    # glTF is y-up: turn the robot frame (z up) so it stands upright
    scene.apply_transform(trimesh.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0]))
    scene.export(out / f"{robot}.glb")
    trimesh.util.concatenate([m for m, _ in parts.values()]).export(out / f"{robot}.stl")
    lo, hi = np.min([m.bounds[0] for m, _ in parts.values()], 0), np.max([m.bounds[1] for m, _ in parts.values()], 0)
    print(robot, f"{len(parts)} parts, {np.round(hi - lo, 1)} mm ->", ", ".join(str(out / f"{robot}.{e}") for e in ("3mf", "glb", "stl")))


if __name__ == "__main__":
    for r in sys.argv[1:] or list(ROBOTS):
        assemble(r)
