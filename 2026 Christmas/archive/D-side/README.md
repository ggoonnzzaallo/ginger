# Alpine Express · Christmas 2026

**Revision D · CAD review**  |  [STEP assembly](export/Alpine-D.step)  |  [Offline viewer](Alpine-D.html)  |  [DXF outlines](export/)  |  [Design log](DECISIONS.md)

![Assembled chair and exploded view of the three-piece rider](Review-D.svg)

Two crossed fir towers carry a single loop through four curled candy-cane ends. The chair faces along the front strand toward the right tower (+X). Its single hook reaches under the seat from the far side. The skier has a combined head, arms and torso plus two identical bent legs. Each thigh rests on the bench and each boot sits on its own ski. Everything except the cord is intended to be edible.

**Travel limit.** Pull and reverse on a straight run. The fixed guide blocks the chair hook at the tower, so a full lap needs manual transfer to the other strand. The hook rests on the cord by gravity. The cord may slip under it. The shuttle in the viewer illustrates placement only.

Download the HTML and open it in a WebGL browser. Drag to rotate, scroll to zoom, or scrub the chair position. The viewer opens on **Chair**. Pick **Rider** and drag the slider to fit the pieces together. **Assembly** shows travel in both directions. The skier keeps facing right on the reverse stroke.

## Trial build

1. Bake a strip first and measure its thickness. These DXFs are finished geometry in millimetres. Allow for dough spread, check slots and trim while warm. Use clean parchment patterns or food-contact suitable cutters. No Rev D cutter has been released.
2. Fit the top slot of A to the bottom slot of B at 90°. The 9.5 mm slots assume 8 mm baked thickness. Both feet sit flush. Set the two assemblies 340 mm apart, with A parallel to the long rope runs. Ice each tree to a base.
3. Place the straight underside of each double cane directly on B, in the same plane as B. Ice the joint. Keep the four curls open. The shorter A panel leaves clearance for the rope behind the tree. Let all joints harden.
4. Feed plain 2 mm cotton kitchen twine through the four openings in a rectangle. At each end, route the connecting section across the outside face of the bar, above the short panel. The nominal path is about 1,001 mm before adding a join. Start with approximately 1.25 m, fit to the baked parts and trim. Keep the join in the middle of the unloaded rear run, away from either curl. Leave slack to avoid pulling the towers over.
5. Position the bench with its 62 mm edge perpendicular to the rope. The 26 mm depth runs along the rope. The hook lies across the rope, with its upright on the far side of the bench. Rest the seat on the hook foot, snug against the upright. Place the foot centerline 17 mm from the rear edge of the bench and 9 mm from the front. Ice the backrest upright on the rear 4 mm of the bench.
6. Dry-fit the rider. Stand the torso on the seat, centered across the width, flat against the backrest. Ice the bottom edge to the seat and the back to the backrest. Face the flat 7 × 10 mm hip ends of both legs against the front of the torso. Set their centerlines 8 mm either side of the seat center, leaving a 9 mm gap between thighs. Ice each hip and thigh to the torso and bench, respectively. Both shins should hang clear of the leading edge.
7. Set both skis parallel on parchment, 16 mm center to center, rounded tips facing right. Set each flat boot sole onto its ski with the heel 33 mm from the tail. Support the bench while the joints harden. Use minimal icing. Extra weight at the ski tips will tip the seat forward.
8. Test the loaded chair over a catch. Aim for roughly 36 mm of sag at midspan. Pull gently. If the rope slips under the hook, slide the chair by hand. Stop if a tower rocks or the cord binds. Remove all twine before serving.

## Cut list for one chair

| DXF | Qty | Finished thickness | Key dimensions in mm |
|---|---:|---:|---|
| 01 Base | 2 | 10 | Ø200 |
| 02 Tree A | 2 | 8 | 248 tall, 109 deep top slot |
| 03 Tree B | 2 | 8 | 280 tall, 141 deep bottom slot |
| 04 Double cane | 2 | 12 | 200 wide, 50 high, 13 web, 12 inner radius |
| 05 Seat and backrest | 2 | 4 | 62 × 26 |
| 06 Head and torso | 1 | 6 | 53 high, arms included |
| 07 Ski | 2 | 4 | 78 × 10 |
| 08 Side hook | 1 | 8 | 72 wide, 129 high, 48 throat |
| 09 Bent leg | 2 | 7 | 35 long × 32 high, boot included |

The top slot of A runs down from 248 to 139 mm above the foot, for 109 mm total. The bottom slot of B reaches 141 mm up, giving 2 mm of vertical relief.

## CAD and checks

Run `python3 alpine.py` to regenerate the 20-body STEP and nine closed DXF profiles. The four touching cord sections represent one loop with a 2 mm square envelope. Run `python3 drawing.py` for the SVG. Run `python3 audit.py` and `python3 motion.py` to check profiles and nominal travel. Use NumPy and cadquery-ocp 7.9 for `python3 occ.py` to reimport solids, check contacts and export meshes. Then run `python3 page.py` to build the viewer and `node verify.cjs` for the viewer math test. Callouts and viewer transforms assume the issued D dimensions.

For uniform-density uniced pieces the estimated center of mass is 0.14 mm behind the rope contact and 0.29 mm toward the viewer. Real icing, cookie warp and density differences can change the balance. The vertical cane is deliberately off-center. Keep the foot close to the dimensions above and check balance with a dry assembly.

[Checks](checks.txt) cover the centered pose, panel clearances and 221 nominal shuttle positions. They do not establish friction, strength, real sag, swing, knot passage, or printability. The assembly is an unconstrained STEP snapshot. The viewer uses a constant-length two-leg approximation. No physical test has been performed.

[Previous studies](archive/) are retained for reference. Old cutters are superseded. Profiles 06 and 08 have changed since C. Profile 09 is new.
