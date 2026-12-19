# Alpine Express · Rev I print kit

Open [Alpine-I-P1S.3mf](Alpine-I-P1S.3mf) as a **project** in Bambu Studio. Print each plate once. The [baking checklist](Alpine-I-BOM.pdf) has one box per cookie and the [CSV](Alpine-I-BOM.csv) has the nominal dimensions in centimeters.

| Plate | Print one of each | Cookies to cut |
|---|---|---|
| [1](Alpine-I-P1.3mf) | Tree A, seat, ski, leg | 2, 2, 4, 4 |
| [2](Alpine-I-P2.3mf) | Tree B, head and torso, backrest | 2, 2, 2 |
| [3](Alpine-I-P3.3mf) | Round base, double cane, chair hook | 2, 2, 2 |

The individual plates are alternatives to the combined file. Use [separate STLs](Alpine-I-Cutters.zip) only for selective reprints. The chair hook nests inside the base ring on plate 3 and lifts off separately. Keep the diagonal orientations and 100% scale. Do not auto-arrange or add brims.

## Printer and cutting

The project uses the P1S with a 0.4 mm nozzle, PLA Basic, textured PEI, 0.20 mm layers, no supports and no brim. Budget roughly 100 g of PLA plus purge allowance. The broad grip sits on the bed. The wall tapers from 0.86 to 0.48 mm. All parts are 13.2 mm tall. The outlines are mirrored on the bed so turning the cutters edge down restores their handedness.

These prints have no food-contact certification. Use them to mark dough through intact food wrap, lift the wrap and finish with a kitchen knife. Keep printed tools and wrap out of the oven. Aim for 8 mm finished thickness, test spread first and clear the slots while warm. See [assembly and anchoring](../README.md#trial-build).

## Source

Run `python3 make.py` and `python3 bom.py` from this directory with NumPy, Pillow and ReportLab. The generator uses the parent export folder for nine profiles. The [production torso](06-Head-torso.dxf) replaces the two folded underarm transitions in the CAD review profile with smooth 2.2 mm reliefs. The hip and seat interfaces are unchanged. Use this outline for cutting part 06.

The generator checks triangle orientation, edge pairing, section offsets, plate boundaries, cutter separation and unique IDs. Cutter thickness builds outward from the dough profile. The 3MF contains editable geometry and settings. Slice before printing.
