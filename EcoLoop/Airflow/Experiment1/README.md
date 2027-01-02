# Experiment 1 | How much air could reach the cartridge?

Start with baseline.csv. Row 7 matches Design B11 = 140 mm, B12 = 20°, B3 = 35°, B8 = 20 sheets at an assumed 5 Pa. The same design appears at 1 and 10 Pa to show uncertainty. Keep B6 at 120 mm, B9 at 1 mm, B10 at 0. Run python airflow.py to reproduce all three CSVs using Python 3. No CAD edits needed.

grid.csv has 320 designs at 5 Pa. sensitivity.csv repeats them at 1 and 10 Pa. Filter fit to width OK. The 118 mm wide blades start roughly 14 mm into an 80 mm taper. At 110 mm inlet width and zero angle the local width is 111.75 mm. This is 6.25 mm too narrow. The width check uses the narrowest point across the rotated blade. Other collisions and supports are outside this check. Ignore flow estimates on interference rows.

## Model assumptions

This is a simplified pressure calculation, not CFD. Available pressure at the scoop is unknown. The three hypothetical pressures are relative to ambient. The model assumes outward bypass flow and zero outlet gauge pressure. It cannot predict entrainment, reverse flow or condenser backpressure. Air density is 1.15 kg/m³ and viscosity is 0.000019 Pa s.

Each local loss is K times half the density times squared speed. Trial K values are 0.5 at the inlet and 1 each for guides, each of two elbows, cartridge entry and exit to atmosphere. Guide and bypass areas use projected blade blockage. Bypass discharge coefficient is assumed to be 0.6. The code halves the possible junction pressure interval until the upstream pressure loss plus junction pressure equals the specified pressure. Inlet flow equals bypass plus cartridge flow.

Sheet friction assumes fully developed laminar flow between smooth plates, with pressure drop 12 × viscosity × length × channel speed / gap². Check entry_length_mm against 120 mm. Longer entry lengths mean the approximation can understate losses. Filter, probe, valve, transition and other duct losses are incomplete or omitted. Sheet area counts two faces only. The model cannot establish CO₂ uptake, detection time, energy savings or a safe diversion fraction.

Next obtain a fan pressure-flow curve and a discharge velocity profile for a specific condenser. Compare bare and ducted condenser operating points with a coupled flow model before claiming any AC impact. Document AI assistance in code generation and independently check assumptions.
