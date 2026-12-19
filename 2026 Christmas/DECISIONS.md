# Christmas 2026 · Design decisions

## H · Curled A hanger and balance review

- Keep the [straight-stem A study](studies/hangers/). Replace the 6 mm return with a further 34° of concentric arc and an 8 mm radius tip. The crook and stem keep a 16 mm width and 8 mm thickness. Profile 08 is the only changed cookie since [G](archive/G-side/).
- Center the hook foot 16.7 mm forward of the rear edge of the bench. Leave 3 mm of extra flat before the inner radius. With both skis and the rider, each uniced chair is 72.4 cm³. The complete tower including the base is 478.0 cm³.
- Save the isometric camera for the future repository cover. The preview is a CAD projection with equal foreshortening and stripes as a decoration guide. This remains a review revision.

### Will the seat tilt?

The [static check](physics.py) uses OpenCascade volumes and centroids of each solid. Equal density makes volume proportional to mass. At 8 mm thickness the front chair's center of mass is 0.006 mm ahead of the center of the contact and 0.016 mm off the rope laterally, 63.2 mm below the rope. Treat both offsets as effectively zero given baking tolerances.

For lateral roll, take the line of reaction through the center of the circular inner hook. Use the arctangent of the lateral offset divided by the distance down from that center to the mass center. For pitch, estimate a point pivot on the cord. The actual 8 mm wide bearing can shift its contact pressure. Perfectly uniform parts give less than 0.1° for both angles. A 2 mm seat group offset predicts about 1.4° of roll or 1.2° of pitch. Putting extra icing equal to 5% of the uniced chair mass on one outside edge gives about 1.6° of roll. Test by hanging low and shifting the bench toward the high side before the icing sets.

### Will the towers tip?

At midspan each run slopes down 50 mm over a horizontal 220 mm on each side of its chair. For chair weight W, the two vertical components add to W. Each run pulls horizontally with W × 220 / (2 × 50). Both runs together pull each tower inward with 4.4 W at a height of 265.7 mm.

Using the inside rim as a pivot gives about 1,169 W·mm of overturning moment, where W denotes one chair's weight. The opposing moment from the tower and the downward line loads is about 564 W·mm. This includes a 75 mm lever for tower weight and 69 mm for the vertical cord load. The ratio is 2.07. The unbonded tower could tip or slide. At 104 mm of sag the ideal rigid calculation is roughly at break-even. Pulling, binding and icing weight may erase a small margin.

Use a stiff common serving surface and a cured royal-icing bond. The CAD keeps the 5 cm sag reference for comparison. This analysis does not rate the icing bond or cookie strength. It neglects rope weight, friction, pull force, swing and nonuniform warp. The slider varies loop length and assumes two identical loads. A physical test remains necessary.
