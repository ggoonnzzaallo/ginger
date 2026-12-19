# Alpine Express · Christmas 2026

**Revision C · CAD review**  |  [STEP assembly](export/Alpine-C.step)  |  [Offline viewer](Alpine-C.html)  |  [DXF outlines](export/)  |  [Design log](DECISIONS.md)

![Dimensioned orthographic sections of the fixed double cane and direct chair hanger](Review-C.svg)

Two crossed fir towers carry a single loop through four curled candy-cane ends. The chair hangs from a single cane with a foot under the seat. Everything except the cord is intended to be edible.

**Travel limit.** Pull and reverse on a straight run. The fixed guide blocks the chair hook at the tower, so a full lap needs manual transfer to the other strand. The hook rests on the cord by gravity. The cord may slip under it. The shuttle in the viewer illustrates placement only.

Download the HTML and open it in a WebGL browser. Drag to rotate, scroll to zoom, or scrub the chair position. The tower and chair tabs isolate the two hooks. The sectional drawing uses a side view of the chair to show how the cane supports the seat.

## Trial build

1. Bake a strip first and measure its thickness. These DXFs are finished geometry in millimetres. Allow for dough spread, check slots and trim while warm. Use clean parchment patterns or food-contact suitable cutters. No Rev C cutter has been released.
2. Fit the top slot of A to the bottom slot of B at 90°. The 9.5 mm slots assume 8 mm baked thickness. Both feet sit flush. Set the two assemblies 340 mm apart, with A parallel to the long rope runs. Ice each tree to a base.
3. Place the straight underside of each double cane directly on B, in the same plane as B. Ice the joint. Keep the four curls open. The shorter A panel leaves clearance for the rope behind the tree. Let all joints harden.
4. Feed plain 2 mm cotton kitchen twine through the four openings in a rectangle. At each end, route the connecting section across the outside face of the bar, above the short panel. The nominal path is about 1,001 mm before adding a join. Start with approximately 1.25 m, fit to the baked parts and trim. Keep the join in the middle of the unloaded rear run, away from either curl. Leave slack to avoid pulling the towers over.
5. Ice the seat onto the lower foot of the upright cane, centered across the width. Ice the backrest to both seat and stem. Use a small marshmallow behind the skier. Ice a ski under each boot. Let the joints fully set before lifting. The chair faces out, perpendicular to the line.
6. Test the empty chair low over a catch, then try the rider. Aim for roughly 36 mm of sag at midspan. Use gentle pulls. If the rope slips through the chair hook, slide the chair by hand. Stop if a tower rocks or the cord binds. Remove all twine before serving.

## Cut list for one chair

| DXF | Qty | Finished thickness | Key dimensions in mm |
|---|---:|---:|---|
| 01 Base | 2 | 10 | Ø200 |
| 02 Tree A | 2 | 8 | 248 tall, 109 deep top slot |
| 03 Tree B | 2 | 8 | 280 tall, 141 deep bottom slot |
| 04 Double cane | 2 | 12 | 200 wide, 50 high, 13 web, 12 inner radius |
| 05 Seat and backrest | 2 | 4 | 62 × 26 |
| 06 Skier | 1 | 4 | 69 high |
| 07 Ski | 2 | 4 | 78 × 10 |
| 08 Chair hook | 1 | 8 | 50 wide, 129 high, 26 throat |

The top slot of A runs down from 248 to 139 mm above the foot, for 109 mm total. The bottom slot of B reaches 141 mm up, giving 2 mm of vertical relief.

## CAD and checks

Run `python3 alpine.py` to regenerate the 19-body STEP and eight closed DXF profiles. The four touching cord sections represent one loop with a 2 mm square envelope. Run `python3 drawing.py` for the SVG. Run `python3 audit.py` and `python3 motion.py` to check profiles and nominal travel. Use NumPy and cadquery-ocp 7.9 for `python3 occ.py` to reimport solids, check contacts and export meshes. Then run `python3 page.py` to build the viewer and `node verify.cjs` for the viewer math test. Callouts and viewer transforms assume the issued C dimensions.

[Checks](checks.txt) cover the centered pose, panel clearances and 221 nominal shuttle positions. They do not establish friction, strength, real sag, swing, knot passage, or printability. The assembly is an unconstrained STEP snapshot. The viewer uses a constant-length two-leg approximation. No physical test has been performed.

[Previous studies](archive/) are retained for reference. The older A cutter files do not fit C.
