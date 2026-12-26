# EcoLoop | Computational feasibility study

**Research question** — Under what combinations of solar irradiance, air resistance and heat-source temperature can a single bed load and release CO₂ in one four-hour window?

## Explore the geometry
Open EcoLoop.FCStd in FreeCAD and press V then F to fit the view. The AC is a static shape copied from Vanessa12029064/FreeCAD, Solar_AC_Unit.FCStd, Git blob 5772b490a77471f255403ed8cbcd34c812da312a. The original assembly remains separate. Its precise extents are approximately 844 × 572.396 × 378 mm. Coordinates follow the source file. Confirm the gravity direction before treating the panel as sun-facing.

To regenerate, activate the original in FreeCAD, choose Macro → Macros and execute Retrofit.FCMacro from the extracted folder. It copies the root shape to a new document and uses the maximum X coordinate plus 150 mm for the cassette origin. Save the new document under a unique name. Edit the millimetre parameters near the top and rerun from the original for coordinated changes. Individual boxes also have editable Data properties. Run Audit.FCMacro on the new tab and see View → Panels → Report view. It checks X separation and pairwise common volume and calculates frame mass. The supplied file was generated headlessly so display colors may differ.

The cassette has a separate air path to avoid assuming the AC fan can overcome filter resistance. During loading, ambient air crosses the bed along Y. During regeneration, assume the bed is isolated and an indirect exchanger supplies heat from the operating AC. The blocks reserve space only. Mounts, thermal connections, valves, product collection, cooling and storage are unresolved. Clearance does not establish ventilation or service access. PV is a separate allocation with no supports modeled.

## Reproduce the numbers
Extract the ZIP. From that folder run these commands with Python 3.8 or newer, using python instead of python3 if needed.

    python3 -m unittest -v
    python3 model.py

The second command prints the default case and replaces sweep.csv with 36 cases. Each row contains inputs followed by outputs. Change Case defaults for a new baseline. The three loops override source_C, sun_W_m2 and pressure_Pa in the sweep. Edit their lists too. All performance inputs are hypothetical screening values, including 425 ppm and 35 °C. No Dallas observations or sorbent data were fitted.

1. **Electricity.** PV area 0.4 × 0.3 m times 600 W/m² times 20% efficiency times 0.8 derating gives 11.52 W. Air power is flow times pressure loss. Divide by fan efficiency and add controls to obtain 6 W. Below 312.5 W/m² the fixed-speed system switches off. No battery or additional regeneration electricity is modeled.
2. **Loading.** Three hours at 0.02 m³/s gives 216 m³. Multiply by P/(RT) for mol of air, then by ppm/1,000,000 and 44.01 g/mol for 159.79 g incoming CO₂. Take the smaller of 20% uptake and 1 kg × 0.8 mol/kg capacity. This assumes a fresh bed and constant average uptake. The 2.32 L bed implies about 431 kg/m³ bulk density. Check that against any chosen material.
3. **Regeneration.** Require source temperature minus 5 K exchanger approach to reach 80 °C. At 50 °C the model assigns zero release even with abundant energy. This threshold approximates a target cycle, not a measured desorption curve. At 85 °C the energy limit matters. One hour × 500 W × 10% recovery gives 180 kJ. Heating the effective thermal mass costs 3 kJ/K × 45 K = 135 kJ. The remaining 45 kJ at 100 kJ/mol releases at most 19.80 g. Full release needs 207.61 kJ total. High temperatures are hypothetical controls. Heat losses beyond the recovery factor and time-dependent heat transfer are omitted.
4. **Materials.** Subtract the inner opening from the outer rectangle and multiply by depth and 2700 kg/m³. The shell weighs 0.536 kg, including 0.429 kg recycled aluminum at an assumed 80% share. Compare shares of 0, 0.5 and 0.8 at constant geometry. This tracks frame mass only. Update the frame formula and pv_m2 manually after CAD changes.

## Fair analysis
Filter the CSV to 600 W/m² and 100 Pa. Plot releasable_g versus source_C alongside loaded_g. Then fix temperature and vary pressure. A zero-load case cannot count as a successful cycle. Compare against recovery=0. Record what changes and which assumptions determine the outcome. The tests verify arithmetic and boundaries, not real-world performance.

For a stronger study, cite hourly Dallas weather and plane-of-array irradiance, AC operating schedules and discharge temperatures, fan curves and published humid-air sorbent working capacity at matching CO₂ concentrations and temperatures. Vary coupled material properties together. Track residual loading before simulating multiple cycles. CO₂ vented back to air cancels capture. Net removal would require verified durable storage and accounting for added AC energy, manufacturing, transport and disposal. No annual removal is inferred.
