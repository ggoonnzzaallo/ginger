# Alpine Express · 2026 Christmas

**Revision B — review before cutting.** One interlocking tree at each end, a single endless rope and one seated skier. All structural parts are edible apart from the twine. The nominal envelope is 540 × 200 × 307 mm.

[STEP assembly](export/Alpine-B.step) · [Offline motion viewer](Alpine-B.html) · [12 DXF profiles](export/) · [Design history](DECISIONS.md)

Download the HTML and open it locally in a WebGL browser. Use **Cycle** or drag the travel slider through a turn. The other tabs isolate the joint, wheel and chair. The model drives the wheel rotation and the rider’s orientation. A real single-point suspension can yaw.

![Plan view, tree slot profiles and wheel section](Review.svg)

## How the moving version works

1. Slide B down over A at 90°. Their slots are 132 mm deep, leaving 2 mm of vertical relief. The finished slot is 9.5 mm for an 8 mm panel. Test a pair of offcuts and adjust to measured thickness. Keep both feet flat and ice the crossed seams and base. Let the joints harden before loading.
2. Center a 60 mm square socket on each crown. Ice an 8 × 28 mm straight pretzel segment upright in the socket. Fix the little washer to the socket, keeping its upper face clean and flat. The washer reduces the rubbing radius. Check the actual rod diameter before sizing the holes.
3. Join the Ø184 lower flange to the Ø180 upper drum concentrically. Keep the Ø11 bores clean and put the double cane flat on top. Let the stack set separately, then drop it over the stationary pretzel. The 2 mm shelf faces up under the line. Check free rotation and keep glue off this bearing. Stripe the cane with royal icing.
4. Fit a single loop of smooth food-grade 2 mm cotton twine around both drums. At 340 mm centers the **level** pitch length is 2 × 340 + π × 182 ≈ 1,252 mm. Start with about 1.5 m before joining. Allow for sag and the join. Adjust the freestanding bases to fit the loop. Do not tension the towers against one another. A bulky join can jam at the drum.
5. Ice the seat and back at right angles. Add a small marshmallow behind the rider and one flat ski under each boot. Run two separate short sling cords under the seat at ±26 mm from center. Pass them over the outside edges of the backrest and seat. Join the four ends to the moving rope with a compact tie biased outward. A loose candy hook will slide instead of driving the chair. Keep it decorative and behind the backrest.
6. Pull the unloaded straight run gently. The chair attachment travels with the rope. Try one empty seat first, then a dummy load over a soft catch. Stop if a wheel binds, the rope climbs off, a base lifts or a seam opens. Remove all twine before serving.

## Cut inventory for one chair

All dimensions are finished targets in mm. The two DXF layers separate profiles and bore punches. Use a parchment pattern or food-contact suitable tools. Measure and trim the narrow slots and holes while warm. Test before committing the whole batch.

| Drawing | Count | Thickness | Role |
|---|---:|---:|---|
| 01 | 2 | 10 | Ø200 base |
| 02, 03 | 2 each | 8 | Crossed fir panels A and B |
| 04 | 2 | 12 | Pin socket, Ø8.6 hole |
| 05 | 2 | 4 | Thrust washer, Ø12 hole |
| 06, 07 | 2 each | 7 | Lower flange and upper drum |
| 08 | 2 | 5 | Double cane across rotating wheel |
| 09 | 2 | 4 | Seat and backrest |
| 10 | 1 | 4 | Skier |
| 11 | 2 | 4 | Skis |
| 12 | 1 | 3 | Optional cane trim |

## What still needs a physical test

**Build one end first.** The near-rim clearance is the critical risk. Pull a short cord with the actual join and hanger around one wheel by hand under a small load. The tie must pass over the lip without riding inward. The model places the vertical sling center only 2 mm outside the flange. A soft tie may collapse inwards. Try a thinner sling or reduce the ledge locally on a scrap test wheel if needed. Keep enough ledge to retain the line.

The CAD uses a 2 mm square rope envelope and round sling segments. It assumes a level rope, centered wheels and a tangent-facing chair. The STEP file has no motion constraints. The preview omits elasticity, drag, knot shape, pitch, free swing and sugar buildup. A taut line sharply increases the sideways load. For a centered load W on one symmetric span with sag f, horizontal force on that run is approximately W × 340 / (4f) in consistent units, plus the return run’s pull. Give the chair slack. Never force a sticky wheel.

## Rebuild and inspect

- Run `python3 alpine.py` with standard Python 3.10+ to write the STEP, closed polyline DXFs with true circular arcs and manifest. The STEP has named solids. Change T and GAP for post-bake fit. The exports describe finished shapes, before cutter wall offsets or dough-spread allowances.
- Run `python3 drawing.py` for the revision B review drawing. Its callouts are specific to the checked dimensions.
- With NumPy and cadquery-ocp 7.9 installed, run `python3 occ.py`, then `python3 motion.py` and `python3 page.py`. The first step tessellates the imported STEP into an intermediate objects.json. The last step embeds those meshes into the offline viewer. Its paths, labels and component count are for this revision. Update those constants if changing the mechanism. Run `node verify.cjs` to check the JavaScript travel math with a mock graphics context.
- See [validation](checks.txt) for the solid checks and the nominal motion bounds. The only modeled overlaps are string segments meeting at wraps, the tie or each other. Clearance estimates exclude knot bulk and free rotation of the hanging chair.
- [Archive A](archive/A-static/) contains a superseded static study. Its 3MF and STLs do **not** fit this moving design. There are no released revision B molds or printer instructions yet.
