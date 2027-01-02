# Can the retrofit remove more CO₂ than it emits?

The 60 mm shift trial is the reference. Run python carbon.py to regenerate both tables. No physical trials, confirmed removal or complete product footprint. AI-assisted research and code. This screen uses published studies, geometry and sensitivity assumptions separately.

## Capture experiment

Hold the scoop, fan assumptions, 40% PEI mass fraction, insert depth and inlet conditions fixed. Compare Design B8 = 20 and B9 = 1 with 28 and 0.7 in separate copies. A 0.7 mm support appears in [Ryu et al., 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12728659/). Finished sheet thickness and mass per area require verification. Retain 24 sheets as an intermediate case.

The model uses the [existing pressure network](../Airflow/FlowStudy2/Simulation/position.py) with channels adjusted to sheet geometry. It holds available head at 1, 2.96108 or 5 Pa. The middle value is from the [broad CFD reference](../Airflow/FlowStudy2/CFD/pairs.csv). Pressure losses are uncertain, especially for developing flow. Geometric face area excludes pores. Solid_L is nominal sheet envelope volume, not pure polymer.

At 2.96108 Pa the 28-sheet model increases face area 40% with 2% less nominal volume. Incoming CO₂ drops from 38.84 to 37.09 g/h. Dividing the two flows shows that single-pass capture fraction must rise by more than 4.73% relative to break even on gross adsorption at equal uptime. If the original fraction were 10%, the new fraction must exceed 10.47%. This is a test criterion, not a prediction. If the same mass of sorbent already saturates, more area may simply shorten time to saturation.

Use time-integrated inlet minus outlet CO₂ molar flow, corrected for moisture, leaks and gas holdup. Track the amount actually recovered, transferred and mineralized. Compare repeat cycles at the same humidity, temperature, gas composition, flow and regeneration conditions. The paper's Figure 16 is productivity versus exposure time for small fixed-bed samples at 35 °C. It does not establish how much a full drawer collects. Air transit time and time until a sheet saturates are distinct. Earlier 9–15 g and 50 g/day examples are not performance data.

## Material screen and evidence

- [Biochar panels](https://doi.org/10.1007/s42773-022-00185-8). A specific magnesium cement particleboard formulation reported 137 kg CO₂ stored per tonne. At that ratio, 1 kg of the same board represents 0.137 kg stored. Do not transfer the result to a different binder, thickness or lifetime. Check residue source, alternative fate, processing emissions, outdoor durability, fire behavior and end of life. Use only verified additional storage that has not been claimed elsewhere.
- [Recycled concrete](https://doi.org/10.1021/acsomega.0c00985). A study on synthesized fines reported 0.19 g CO₂ per gram of fines under its test conditions. At that ratio 1 kg CO₂ requires about 5.3 kg fines. Field waste varies. Atmospheric pressure does not imply atmospheric concentration. Investigate a downstream mineralization partner, including handling, water and transport. Subtract [natural carbonation](https://doi.org/10.1088/1748-9326/ac9490) that would occur anyway. Carbon mineralized from the drawer counts once.
- [Waste-derived sorbent](https://doi.org/10.1016/j.scitotenv.2024.174887). Modified waste biochar achieved 1.17 mmol/g in its study. This is a research comparator only. Do not assume untreated char works like it or compare unlike cycle data. [Biomass-derived chitosan](https://doi.org/10.1246/cl.130675) tested at 15 kPa CO₂ is not a suitable atmospheric benchmark. No material handling proposed.
- [Aluminum recycling](https://international-aluminium.org/landing/aluminium-recycling/) saves about 95% of primary production energy according to the industry association. Direct reuse avoids remelting. This does not justify a 95% emissions deduction. [Recycled plastics study](https://doi.org/10.1007/s11367-020-01853-2) highlights how accounting choices and end of life affect results. Seek product-specific declarations for recycled ducting and compare lifetime with virgin alternatives.
- [Industrial capture LCA](https://doi.org/10.1038/s41560-020-00771-9) identifies energy supply, sorbents and construction as important. Its industrial footprint is not an emission factor for this design.

## What to count

The CAD trial's upright and cross-rail solids sum to 2.967 L or about 8.01 kg if solid aluminum at 2.70 kg/L. The seven main duct wall objects total 2.636 L. Both service cheeks together are 0.519 L. These selected shape volumes exclude fixtures, other modules and manufacturing losses. They are not measured masses. Compare reclaimed hollow rails first. Include processing, joining, electricity, shipping, solar hardware, sensors and PEI supports. Assess structural strength separately.

At the factory gate compare verified additional carbon retained in the materials with all upstream and assembly emissions. Record waste diverted separately. For a lifetime comparison subtract electricity, additional AC load, replacement, transport, CO₂ handling and final disposal emissions, including any release of previously credited carbon. Use an existing AC without the retrofit as the baseline. Avoided refrigerant emissions are separate from carbon removal.

budget.csv assumes 900 ten-hour days over five years. Values are illustrative thresholds, not Dallas measurements. Other lifecycle emissions include all non-operating-electricity burdens net of eligible material storage. Example: 50 g durably stored per day gives 45 kg over five years. A 20 kg other footprint leaves 25 kg for electricity. At 0.4 kg CO₂e/kWh, an average additional 6.94 W over operating hours cancels that remainder. Include standby energy. Negative thresholds mean no nonnegative power works. Replace assumptions with verified data before making environmental claims.

## Interactive comparison

Open Carbon_Trial_28.FCStd and double-click Compare. Yellow B7 and C7 are assumed percentages. Try 10 and 11. C9 gives the estimated hourly difference if those fractions hold, C10 the trial fraction needed to tie. Values above 100% are infeasible. This is a sensitivity exercise, not an adsorption measurement. Rebuilding with BuildPosition creates a new geometry document without this comparison sheet.
