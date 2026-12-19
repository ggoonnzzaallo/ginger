# Alpine Express · Christmas 2026

**Rev G · CAD review**  |  [STEP](export/Alpine-G.step)  |  [Offline viewer](Alpine-G.html)  |  [DXFs](export/)  |  [Decision log](DECISIONS.md)

![Two chairs on one loop with dimensions in centimeters](Review-G.svg)

Allow **61 × 22.4 cm** at rest plus room for your hands. Height is **30.5 cm**, with the trees **46 cm apart** on 15 cm bases. Download the HTML and open it in a WebGL browser. Use **Shuttle** to see both chairs travel. Drag to rotate and scroll to zoom. **Chair** shows one complete assembly. **Rider**, **Seat fit** and **Tower lock** have sliders for inspecting joints.

## Smaller chairs with a wider crook

![Old and new single-piece hangers at the same scale](Cane-G.svg)

One hanger per chair. Each is 10.7 cm tall and 1.6 cm wide across the upright and crook. The stem flares into the bend, with a short 0.9 cm shelf under the seat for ski clearance. All cookies have the same 0.8 cm target thickness.

The complete uniced moving assembly is 74.7 cm³ per chair including rider and skis, down from 86.7 cm³. At equal density that's about 14% lighter per chair. The two together weigh about 72% more than one Rev F chair. Actual weight depends on the dough and icing. **Trial one loaded chair before adding the second.** Strength, bake behavior and stability have not been physically tested.

## Cut list for 24 cookies

The ten DXFs and the STEP use millimeters. The viewer uses centimeters. Aim for 8 mm finished thickness, measure a test piece, and allow for spread. Clear slots while warm and keep icing off sliding surfaces. These are review outlines. No production cutters issued.

| Profile | Count | Finished size in cm |
|---|---:|---|
| 01 Base | 2 | Ø15 |
| 02 Tree A | 2 | 29.2 tall, 1.2 wide top slot |
| 03 Tree B | 2 | 28 tall, 1.2 wide bottom slot |
| 04 Double cane | 2 | 20 × 5.4 |
| 05 Seat | 2 | 5.4 × 3.4 |
| 06 Head and torso | 2 | 4.3 tall |
| 07 Ski | 4 | 5.6 × 1 |
| 08 Chair hook | 2 | 8.55 wide × 10.7 tall |
| 09 Bent leg | 4 | 2.5 × 2.9 |
| 10 Sleigh back | 2 | About 5.8 × 3.1 |

## Trial build

1. Cross A and B with A parallel to the long runs. The 12 mm slots leave 2 mm per side at nominal thickness. Center the panels, set both feet flush and ice to the bases.
2. Lower each crossbar through A's fork and seat its rounded 20 × 12 mm tongue in B's 24 × 15 mm notch. Both shoulders rest on B. Center and ice the joint to restrain lifting and rocking. Let it cure.
3. Thread one 2 mm cord through all four curls. Take each short return around the outside of A. Allow about 1.5 m for the nominal 1.276 m loop plus a join and adjustment. Keep the join away from the hooks and guides. Leave slack. The model assumes 5 cm sag at each midpoint when the two chairs pass.
4. For the front chair, face the seat slots right and keep the cane upright on the far side. Ice the bench onto the integral shelf. Put the shelf centerline 16.5 mm from the rear edge. Leave 9 mm between the far seat edge and the upright for a 3 mm flat before the R6 bend.
5. Stand the backrest flush with the rear edge. Center the torso against it. Drop each shin into its slot with the thigh on the bench. Ice at the hips and seat. Space the skis 20 mm apart on center. The heel starts about 24 mm from the tail. Ice the boots to the skis and support the chair until cured.
6. Test the front chair over a tray. If it holds, make an identical chair and rotate the whole thing 180° on the rear strand. The CAD starts them 7.5 cm either side of midspan. Pull gently, stopping if the line binds or either tower rocks. **Reverse before the towers.** The fixed curls block a full lap. The chair hooks may slip. Remove the cord before serving.

## Verification and rebuild

[Checks](checks.txt) include 28 valid STEP solids, 281 paired positions, joint tests, ten closed profiles and viewer control checks. Uniform 7, 8, 9 and 10 mm builds passed the static fit tests. The 10 mm trial left only 1 mm above the skis. Uneven thickness, warping, icing, free swing and cord friction are outside the model. The two straight runs are idealized as straight slopes on either side of each hook.

Run `python3 alpine.py`, then `python3 occ.py` with NumPy and cadquery-ocp 7.9, then `python3 page.py`. Use `python3 drawing.py` with NumPy and Pillow and `python3 compare.py` to rebuild the diagrams. Run `python3 audit.py`, `python3 motion.py` and `node verify.cjs` for profile, travel and viewer math tests. The viewer test uses a mocked WebGL context. For alternate thicknesses run alpine.py and occ.py from a clean scratch directory with COOKIE_MM set to the same thickness in mm for both commands. Callouts and viewer assume the issued 8 mm design.
