# Chair hanger silhouettes · Rev G study

![Current and proposed candy cane hangers without decorative stripes](Hangers.svg)

The goal is to see a candy cane in silhouette. Both alternatives move the rounded tip above the skier and keep the 16 mm width through the hook and stem. The seat and rider use the same cut profiles as Rev G. The hanger is a single flat 8 mm cookie with a relieved foot.

| Geometry | Rev G | A · Straight | B · Offset |
|---|---:|---:|---:|
| Outer span across the hook | 8.55 cm | 5.0 cm | 5.2 cm |
| Height of hanger | 10.7 cm | 11.8 cm | 11.6 cm |
| Nearest head or torso clearance at nominal thickness | 5.3 mm | 7.9 mm | 7.9 mm |
| Uniced volume per loaded chair | 74.7 cm³ | 71.9 cm³ | 72.1 cm³ |

**A** has a single 15.4° lean from the seat into a small semicircular hook. **B** has an upright hook with a curved offset below. I prefer A for its simpler silhouette. Both gain a little height so the crook can clear the head. No production tooling changed.

[Assembly A](Hanger-A.step) · [Outline A](Hanger-A.dxf) · [Assembly B](Hanger-B.step) · [Outline B](Hanger-B.dxf)

The STEP files show the whole lift with both hangers replaced. The DXFs cover the hanger only in mm. Each candidate passed static CAD fit checks at uniform 7, 8, 9 and 10 mm thickness and the paired travel check. Physical strength, spread and rope behavior remain untested.

Run python3 study.py A and python3 study.py B from here with the Rev G dependencies, then python3 plate.py. The generated assemblies in each option's export subdirectory retain the base generator's Alpine-G.step name. The hanger file is 08-Chair-hook.dxf. COOKIE_MM selects alternate thicknesses. See [checks](checks.txt).
