# Airflow study 2 | Position and clearance

[Open EcoLoop_Position.FCStd](EcoLoop_Position.FCStd) directly in FreeCAD. Use V then F to fit. The original condenser and prior airflow file are unchanged. This is a computational comparison only.

![Position study](Position.jpg)

## How to reproduce the comparison

Edit the Design sheet in column B. Run BuildPosition.FCMacro with the edited document active. Each run opens a fresh model. Save each trial under its own name. PositionStudy reports virtual sample coordinates and projected areas. ViewsPosition.FCMacro switches presentations. Keep the scoop 140 mm wide, guides at 20°, bypass at 35° and 20 sheets for the first comparison. The new minimum width of 120 mm avoids the earlier width conflict.

| Trial | B13 left shift (mm) | B14 front gap (mm) | Mouth projected inside 185 mm circle |
|---|---:|---:|---:|
| Previous alignment and gap | 0 | 50 | 21.94% |
| Change only distance | 0 | 500 | 21.94% |
| Change only alignment from previous row | 40 | 500 | 50.15% |

Front gap starts at the most forward CAD envelope, y = −350 mm. The ring is farther back, near −295 mm. The new gap adds 450 mm of straight duct and increases the footprint. A longer duct can add resistance. The discharge can spread or turn. The projected percentage ignores distance, so it cannot predict captured airflow. The 40 mm shift is a test choice, not an optimum.

## Evidence and limits

1. [Daikin RXM-R specifications](https://www.daikin.eu/en_us/products/product.table.html/RXM-R.html) list RXM35R5V1B at 840 × 552 × 350 mm (width × height × depth). The CAD measures about 844 × 572 × 378 mm. Model identity is unknown. The [manufacturer guide, section 6.1.1, p. 26](https://www.daikin.co.uk/content/dam/document-library/Installer-reference-guide/ac/split/RXM-R,ARXM-R_Installer%20reference%20guide_4PEN519439-8L_English.pdf) shows over 300 mm in one front-wall arrangement and warns about wind and recirculation. No approval for a scoop is implied.
2. [Hot-wire measurements around an outdoor unit](https://doi.org/10.1063/5.0246540) show uneven radial discharge. [A separate axial-fan experiment](https://doi.org/10.2298/TSCI160417197J) measured changing profiles at five downstream stations. No universal distance correction follows. [Another condenser study](https://doi.org/10.1088/1757-899X/691/1/012027) tested 4.5, 6 and 7.5 m/s. These are experimental inputs, not typical velocities at this inlet.
3. [Split AC obstruction experiment](https://doi.org/10.11113/jt.v82.14185) reported a 46% cooling capacity reduction at 10 cm from a 1 m tall front obstruction and no significant effect at 50 cm or more in that setup. The obstruction differs from this scoop. [DOE fan sourcebook, Fig. 1-2](https://www.energy.gov/sites/default/files/2014/05/f16/fan_sourcebook.pdf) explains flow losses and system curves. No acceptable added pressure for the original unit was established.
4. [R32 outdoor-unit room CFD](https://doi.org/10.1007/s44189-023-00035-7) found ventilation openings and installation height affected concentration in an enclosure. Open-air detector performance needs a separate model. The purple points replace physical sensor stands to avoid adding obstacles. S2 and S4 compare height at fixed x and y. S1 samples near discharge, S3 inside the duct. Compare fan on/off and opposing crosswinds at identical virtual source and threshold conditions. Count missed detections. No real releases.

Research notes use publisher abstracts for the journal findings. Verify full methods before applying them quantitatively.

## What can be calculated now?

The earlier 5.29 Pa was estimated pressure needed inside the original branch for 20 L/s through 20 sheets. It was neither measured nor a permissible AC backpressure. Even with ideal conversion, speed equivalent = sqrt(2 × 5.29 / 1.15) = 3.03 m/s. At 50% conversion it is 4.29 m/s. Neither is a prediction for the new geometry. Update branch losses and compare bare and ducted airflow, cooling and input power using a matched fan curve or validated flow model. No capture rate, energy savings or detector effectiveness established.
