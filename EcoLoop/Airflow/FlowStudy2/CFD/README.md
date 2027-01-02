# Intake CFD screen | 500 mm gap

Use [the 60 mm trial](../Simulation/Trial_500_60.FCStd) alongside [the 40 mm reference](../EcoLoop_Position.FCStd). Keep the 140 × 170 mm opening, 20 sheets, 35° bypass and 20° guides. Only the intake position changes within each pair.

![Predicted speed profiles](Profiles.png)

## What changed

The earlier screen prescribed the shape at every distance. Here a reduced axisymmetric CFD calculation evolves the jet from the same two smooth inlet shapes. With ring discharge, the earlier peak at the intake plane is about 252 mm from the fan axis. The new reference calculation places it near 128 mm. Mixing fills in the slow center. That difference reverses the ranking for this case. Both profiles are hypothetical.

At 4.5 m/s equivalent inlet speed, effective viscosity 0.01 m²/s, pressure recovery 0.5 and no drift, estimated cartridge flows are 13.07 versus 14.59 L/s (center) and 13.86 versus 14.65 L/s (ring). Available heads for 60 mm are roughly 3 Pa. The estimated 20 L/s target needs about 5.3 Pa. The target was chosen for comparison and is not a minimum for adsorption.

## Reproduce

Run python jet.py then python compare.py with NumPy, SciPy and Matplotlib. Use the sibling Simulation/position.py from the repository or the copy beside jet.py in the download. In pairs.csv filter mixing_m2_s = 0.01, recovery = 0.5 and drift_mm = 0. Positive gain means the 60 mm setting passes more air. Recovery is a fraction of incident dynamic pressure, unrelated to heat recovery.

## Scope and checks

The free jet is steady, incompressible, axisymmetric and has constant ambient pressure. March the axial boundary-layer momentum equation from the reference ring to the opening 555 mm away. With q = integral from 0 to r of u r dr, solve du/dx at fixed q = d/dq (nu r² u du/dq). Recover radius from d(r²)/dq = 2/u. Use implicit finite volumes with lagged diffusivity and zero momentum flux at q = 0 and 0.22 m³/s per radian. Effective viscosity is a mixing assumption, not molecular air viscosity. The three values bracket model sensitivity only. This simplified formulation cannot model swirl, separated flow or upstream feedback.

The code checks axial momentum, inlet normalization and a constant-viscosity analytical round jet. Reference analytical relative integrated error falls from 0.070% to 0.017% with refinement. See checks.csv for 600 to 2400 cells. Grid refinement changed reference flows by under 0.01 L/s. This verifies numerical consistency only.

For the 100 × 100 mouth grid use recovery × 1.15 × mean(u²)/2 as available pressure. Solve the previous pressure-loss network including bypass and cap total incoming flow at mean(u) × mouth area. Duct flow is a lumped estimate. No 3D grille, fan, duct walls, wind or refrigerant transport is resolved. The ±50 mm drift shifts the sampled profile horizontally as a sensitivity check, positive toward the intake. It is not a wind simulation. The 60 mm option wins 51 of 54 paired assumptions, including all 18 without drift. Some shifted cases exceed 20 L/s. Counts are not probabilities.

Before choosing a final position, compare to a model-specific outlet velocity map and fan curve, then evaluate bare and ducted cooling performance. No CO₂ uptake or sensor response is inferred. AI-assisted code and analysis. Keep separate from measured results.
