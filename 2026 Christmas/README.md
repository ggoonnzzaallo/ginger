# Alpine Express · Christmas 2026

**Rev F · CAD review**  |  [STEP](export/Alpine-F.step)  |  [Offline viewer](Alpine-F.html)  |  [DXFs](export/)  |  [Decision log](DECISIONS.md)

![Dimensions, tower joint, side cane and seat slots](Review-F.svg)

Allow **61 × 22 cm** for the model at rest and extra space to pull the line. It stands **30.5 cm tall**. The trees sit **46 cm apart** on 15 cm bases. The front of the hook projects beyond the 20 cm crossbars. Open the downloaded HTML in a WebGL browser. Toggle **Dimensions** or choose **Top** to see the depth. Drag to orbit, scroll to zoom and use the sliders in **Tower lock**, **Rider** and **Seat fit**.

## One thickness for all 16 cookies

Aim for **8 mm finished thickness** on all ten profiles. The slot openings are part of the outlines. The DXFs and STEP use millimeters. The assembly viewer uses centimeters. Test a strip first, allow for spread, and clear the notches while warm. These are review profiles. No production molds have been issued.

| DXF | Quantity | Finished size in cm |
|---|---:|---|
| 01 Base | 2 | Ø15 |
| 02 Tree A | 2 | 29.2 tall, 1.2 wide top slot |
| 03 Tree B | 2 | 28 tall, 1.2 wide bottom slot |
| 04 Double cane | 2 | 20 × 5.4 including curls |
| 05 Seat | 1 | 6.6 × 3.4, two open slots |
| 06 Head and torso | 1 | 5.3 tall |
| 07 Ski | 2 | 6.8 × 1 |
| 08 Chair hook | 1 | 9.5 wide × 14.15 tall, integral foot |
| 09 Bent leg | 2 | 2.7 × 3 including boot |
| 10 Sleigh back | 1 | About 7 × 3.8 |

## Trial build

1. Cross A and B at right angles with A along the rope runs. The 12 mm slots leave 2 mm per side at nominal thickness. Set both feet flush, center the panels and ice to the bases. Let the joints set.
2. Lower the tapered bar through A's fork. Its rounded 20 × 12 mm tongue goes into the 24 × 15 mm notch in B. The shoulders sit on B. Hold it centered and ice both joints. The fork and key limit movement in both horizontal directions. Icing still has to resist lift and rocking.
3. Thread a single 2 mm cord through the four curls. Take each short return around the outside of the raised fork. Allow about 1.5 m for a nominal 1.265 m path plus a join and adjustment. Keep the knot near the middle of the rear run and leave slack. The CAD assumes a 5 cm loaded midpoint drop.
4. The entire chair hanger is one flat cookie. Place the bench across its foot, slots facing the right tower and upright on the far side. Position the center of the foot about 16.5 mm forward of the seat's rear edge. Leave 9 mm between the side of the seat and the upright, giving 3 mm of extra flat before the inside radius. Ice in place.
5. Stand the curved backrest flush with the rear edge. Center the torso against it and lower the two legs into the seat slots, resting their thighs on the bench and their hips against the torso. Use icing to fill gaps. The rounded slots set the shin positions 22 mm apart. Ice each boot onto a ski, parallel to travel, with the heel about 27 mm from the tail. Brace while curing.
6. Test the chair over a tray before hanging. The single hook bears directly on the cord and can slip. Pull gently and reverse before either tower. A full lap requires transferring the hook by hand past the fixed guides. Stop if the bases rock or the cord binds. Remove the cord before serving.

## Verification and rebuild

[Checks](checks.txt) include a STEP reimport, static interference, two-axis capture, shin insertion, ten closed profiles and 281 positions over 28 cm of shuttle travel. Separate uniform 7, 8, 9 and 10 mm builds passed the fit checks with fixed cut profiles. At 10 mm only 1 mm remains between skis and hanger. The trial assumes one thickness per build. Local warping, uneven spread, icing, strength, friction, swing and tipping need physical testing. The thicker chair adds weight and the smaller bases give less leverage against tipping.

Run `python3 alpine.py`, then `python3 occ.py` with NumPy and cadquery-ocp 7.9, then `python3 page.py`. Use `python3 drawing.py` with NumPy and Pillow for the drawing. Run `python3 audit.py`, `python3 motion.py` and `node verify.cjs` for profile, travel and viewer math tests. The viewer test uses a mocked WebGL context. For alternate thicknesses run alpine.py and occ.py from a clean scratch directory with COOKIE_MM set to the same thickness in mm for both commands. The drawing labels, travel math and viewer assume the nominal 8 mm build.

[Archive](archive/) contains older studies and superseded cutters.
