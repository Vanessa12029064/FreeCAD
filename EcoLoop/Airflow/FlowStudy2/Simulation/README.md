# Intake position sensitivity study

Open Comparison.png first. Trial_500_60.FCStd is a separate FreeCAD comparison with Design B13 = 60 mm and B14 = 500 mm. Use the parent folder's BuildPosition macro for edits. The reference file uses 40 and 500 respectively. Both use a 140 mm inlet, 20° guide, 35° bypass and 20 sheets. The [parent notes](../README.md) document the design and sources.

## Decision

Keep the reference while testing both alignments. The 60 mm shift improves flow in every broad-profile case at 500 mm and reduces it in every ring-profile case. Counts are sensitivity cases, not odds. Neither profile is calibrated. Moving the 60 mm shift from 500 to 350 mm clearance raises modeled flow in all 54 paired scenarios, but the model does not feed obstruction effects back into the fan. No acceptable clearance, AC power change, cooling loss, sensor performance or CO₂ capture rate follows from this comparison.

## Reproduce

Run python position.py with NumPy, then python chart.py with Matplotlib. positions.csv summarizes 40 layouts. scenarios.csv covers 54 parameter combinations per layout. Filter gap_mm to 500 and compare left_mm 40 and 60 at identical speed, spread, recovery and profile. Compare against a provisional 20 L/s target carried over from Experiment 1. No target is a measured requirement.

## Equations and checks

- This is a steady one-way pressure network, not CFD. The incoming jet has an assumed momentum-equivalent speed U of 3, 4.5 or 6 m/s across a reference disk of radius R = 185 mm. Jet width W = R + k × axial distance from the reference ring, with k = 0.06, 0.12 or 0.18. At radial distance r let h = (r/W)². Squared axial speed is proportional to h^p exp(−h²), where p = 0 for broad and 1 for ring. Normalization keeps the integral of squared speed at πR²U². These trial shapes omit wind, swirl, true hub geometry and recirculation.
- Average across an 80 × 80 midpoint grid. Available pressure = recovery × density × mean squared speed / 2. Recovery values 0.25, 0.5 and 0.75 are hypothetical. Limit inlet flow to incident integrated volume flux. Inlet includes outward bypass. The speed column in positions.csv is the threshold under the reference shape, spread and recovery.
- Use the [previous duct loss model](../../Experiment1/README.md) plus Darcy loss f L/D × density × velocity²/2 on added duct length only. Assume f = 0.03. Shift lengthens the rising section before the tee, clearance lengthens the return after it. The original 5.291 Pa pressure check is preserved. Doubling grid resolution changed reference flows by under 0.001 L/s. This checks numerical consistency only.
- Next obtain a model-specific discharge map at the scoop plane and compare bare versus ducted condenser operating points in a coupled flow model. Use the same wind and fan controls. Until then no position is validated. Simulation and code created with AI assistance.
