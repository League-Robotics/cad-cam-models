"""STEP -> STL, one mesh per solid plus the whole, with FreeCAD (run with freecadcmd).

    STEP2STL="in.step;out_prefix" /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd cutebots/parts/step2stl.py

Writes <out_prefix>.stl (everything) and <out_prefix>.<i>.stl per solid when there is more
than one, and prints each solid's bounding box (mm) and volume, to pick datums from.
"""
import os
import Part, Mesh, MeshPart

src, out = os.environ["STEP2STL"].split(";")
shape = Part.Shape()
shape.read(src)
solids = shape.Solids or [shape]

def mesh(s, path):
    m = MeshPart.meshFromShape(Shape=s, LinearDeflection=0.03, AngularDeflection=0.25, Relative=False)
    m.write(path)

mesh(shape, out + ".stl")
b = shape.BoundBox
print(f"ALL {b.XMin:.2f} {b.XMax:.2f} {b.YMin:.2f} {b.YMax:.2f} {b.ZMin:.2f} {b.ZMax:.2f} solids {len(solids)}")
if len(solids) > 1:
    for i, s in enumerate(solids):
        b = s.BoundBox
        mesh(s, f"{out}.{i}.stl")
        print(f"  {i} {b.XMin:.2f} {b.XMax:.2f} {b.YMin:.2f} {b.YMax:.2f} {b.ZMin:.2f} {b.ZMax:.2f} vol {s.Volume:.1f}")
