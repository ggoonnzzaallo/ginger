# Alpine Express · Christmas 2026

**Revision E · CAD review**  |  [STEP assembly](export/Alpine-E.step)  |  [Offline viewer](Alpine-E.html)  |  [DXF outlines](export/)  |  [Design log](DECISIONS.md)

![Center boom, tower key and seat bend](Review-E.svg)

The striped boom runs down the middle of the chair, behind the skier and under the seat. A second flat cookie hooks directly over the rope. The two pieces cross above the skier, so the skis point along the front run. Everything except the single cord is intended to be edible.

Download the HTML and open it in a WebGL browser. Drag to rotate and scroll to zoom. **Assembly** shows the trees 400 mm apart, center to center. **Chair** shows the rider. Use **Boom joint**, **Rider** and **Tower curls** to pull those joints apart with the slider. Stripes show suggested icing only.

**Motion limit.** Pull gently and reverse before either tower. The hook cannot pass through the fixed guides. Transfer it to the other strand by hand for a full circuit. The hook may also slip on the line. The viewer illustrates placement only.

## Trial assembly

1. Check a baked strip against the intended thickness. The DXFs show finished geometry in millimetres. Allow for spread, check the slots and trim while warm. Start with the small hook and boom to check the fit before baking the large panels. No production cutters released yet.
2. Cross the trees at 90°. Fit the top slot of A to the bottom slot of B. Their 9.5 mm slots assume 8 mm thick panels and leave 2 mm of vertical relief. Both feet should sit flush. Ice to the bases with panel A parallel to the long runs. The two bases leave 200 mm of clear space between their edges.
3. Drop the tongue under each double cane into the matching notch at the top of B. Both shoulders should sit on the tree, leaving 2 mm under the tongue. Ice the shoulders and key to prevent lift and rocking. Keep the curls clear. Let the joints harden.
4. Thread a single 2 mm cord through the four curls in a rectangle, with the short returns outside the bars and above A. The nominal path is 1,122 mm before a join. Start with about 1.4 m, fit to the actual build and trim. Keep the join near the center of the rear run, clear of the curls. Leave slack.
5. Hold the upper hook across the line with its lower notch facing up. Turn the center boom perpendicular to the hook, open side facing the right tower. Lower its top arm onto the hook so the two slots mesh. Center the joint and ice it. Each slot is 11.5 mm wide and 6 mm deep with rounded corners. Support both pieces while the icing hardens.
6. Center the 62 mm width of the bench across the 8 mm boom. Its 26 mm depth runs along the rope. Set the rear edge 9 mm forward of the inside face of the upright. This leaves 3 mm of flat before the R6 bend. Ice the bench to the foot and the backrest to the rear 4 mm of the bench. Leave the gap behind the backrest open.
7. Dry-fit the rider. Stand the torso on the seat, centered across the width, flat against the backrest. Ice the bottom edge to the seat and the back to the backrest. Face the flat 7 × 10 mm hip ends of both legs against the front of the torso. Set their centerlines 8 mm either side of the seat center, leaving a 9 mm gap between thighs. Ice each hip and thigh to the torso and bench, respectively. Both shins should hang clear of the leading edge.
8. Set both skis parallel on parchment, 16 mm center to center, rounded tips facing right. Set each flat boot sole onto its ski with the heel 33 mm from the tail. Support the bench while the joints harden. Use minimal icing. Extra weight at the ski tips will tip the seat forward.
9. Support the chair until cured. Test it low over a tray and check balance before hanging it on the lift. The CAD assumes 43 mm of sag at midspan. Stop if a tower rocks or the cord binds. Remove the cord before serving.

## Cut list for one chair and both towers

| DXF | Qty | Finished thickness in mm | Key dimensions in mm |
|---|---:|---:|---|
| 01 Base | 2 | 10 | Ø200 |
| 02 Tree A | 2 | 8 | 248 tall, 109 deep top slot |
| 03 Tree B | 2 | 8 | 280 tall, 141 deep bottom slot, 23 × 14 crown notch |
| 04 Double cane | 2 | 12 | 200 wide, 54 high, 20 × 12 tongue |
| 05 Seat and backrest | 2 | 4 | 62 × 26 |
| 06 Head and torso | 1 | 6 | 53 high, arms included |
| 07 Ski | 2 | 4 | 78 × 10 |
| 08 Chair hook | 1 | 8 | 56 wide, 75 high, 18 inside radius |
| 09 Bent leg | 2 | 7 | 35 long × 32 high, boot included |
| 10 Center boom | 1 | 8 | 46 wide, 100 high, R6 inside foot |

## CAD checks

Run `python3 alpine.py` for 21 STEP solids and ten DXF profiles. Four touching sections represent one cord with a 2 mm square envelope. Run `python3 drawing.py` for the SVG. Use `python3 audit.py` and `python3 motion.py` for profile and travel checks. Install NumPy and cadquery-ocp 7.9 for `python3 occ.py` to reimport the STEP, check contacts and generate viewer meshes. Then run `python3 page.py` and `node verify.cjs` for the viewer and its math checks. Callouts and viewer transforms assume the issued E dimensions.

[Checks](checks.txt) cover static interference, joint fit and 241 nominal positions. The uniced, uniform-density chair has an estimated center of mass within 0.2 mm of the rope in plan. Actual balance, strength, swing, friction and baked fit remain untested. The STEP is a static snapshot. The viewer approximates a constant-length shuttle.

[Earlier studies](archive/) include superseded cutters. Compared with D, profile 02 has slightly rounder top corners, 03, 04 and 08 have new joint geometry, and 10 is new.
