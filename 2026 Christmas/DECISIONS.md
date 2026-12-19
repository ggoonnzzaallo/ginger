# Rev I · Swept firs and tree joint

[Rev H decisions](archive/H-curl/DECISIONS.md) · [Profile comparison](Fir-I.svg) · [Joint positions](Joint-I.svg)

## Silhouette

Four curved tiers replace three straight ones. Staggering the tips across A and B gives the tree depth from an angle. The lower branches flare out to about 14.1 cm across. Rounded ends keep the tips blunt. Rotate the second assembly 180° around vertical to mirror it with the same two cutouts.

Both 52 mm feet, the 12 mm slots and the two-axis crossbar lock retain their dimensions. Only the two tree DXFs changed. The [CAD checks](checks.txt) include 14 insertion positions for each tree at 7, 8, 9 and 10 mm uniform thickness. Physical fit still depends on spread and warping.

## Viewer

The earlier Tree joint view fixed panel B 86 mm above the base and disabled the controls. The new tab starts seated. Panel B moves vertically through 340 mm, leaving 48 mm of air above A at full lift. The view follows both panels. The [viewer test](verify.cjs) checks the controls and projected bounds using a mocked WebGL context.

## Balance

The two chairs are unchanged. The [static estimate](physics.txt) accounts for the revised tree mass and mirrored silhouettes. At midspan the overturning moment is 2.06 times the restoring moment at 5 cm sag and 0.86 times at 12 cm sag. Anchor both bases before loading. The model excludes swinging and pulling loads. This revision is for CAD review before making cutters.
