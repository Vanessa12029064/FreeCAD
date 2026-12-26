# EcoLoop V2 | Two alternating beds

![Open inspection view](Cutaway.jpg)

Open **EcoLoop_V2.FCStd** in FreeCAD 1.0 or later. Press V then F to fit. The inspection view hides service panels and inlet hardware so you can see inside. Select a part and press Space to toggle it. The imported AC is a single reference. Each new named feature has editable placement. Repeated details such as fins or blades are grouped shapes.

## Explore the project

Download this directory together. In FreeCAD use Macro → Macros, select the directory and execute **Views.FCMacro** with V2 active. It also restores colors and camera if your version displays the file differently. Start from a fresh copy. The macro stores each first placement as Home and resets later manual moves when switching views.

* **Assembled** restores intake louvers, filters and access panels. Rotate to the rear for the two fans.
* **Exploded** separates the solar layers, panels, drawers and fan hardware along display offsets. These offsets illustrate relationships, not a disassembly sequence.
* **Cutaway** removes selected front and side parts and shows blue airflow arrows. The two JPEG assembly previews omit the clear glass for visibility. The exploded preview shows it opaque. Images are software projections of tessellated CAD geometry.
* **HR00–03** compare no coil, lateral, upper and downstream locations. Nondefault placements omit connecting lines. The upper study omits the stand. These are location studies only.

[Assembled](Assembled.jpg) · [Exploded](Exploded.jpg)

## Change a dimension

Open Design. Columns A–D give parameter, value, minimum and maximum. Units are mm except tilt in degrees. Edit B, finish the cell and run **Build.FCMacro** with that document active. The sheet supplies rebuild inputs. Edits do not update existing shapes automatically. A new document opens. Save it with a new name. You can also start with the original Solar_AC_Unit active for defaults. The macro never saves over a file. Changes to individual static shapes do not carry into rebuilds.

Example experiment — B2 controls cell center spacing. Try 20 instead of 16. The generation loop offsets alternate rows by half a pitch, constructs six-sided holes and extrudes the surrounding face. Each core changes from 149 to 73 channels. Open width across flats is pitch minus 1.8 mm. The cells show bulk airflow passages. Microscopic porosity and coating are unspecified. B1 changes tilt, B3 fin pitch, B4 cabinet gap, B5 collector width and B6 core depth. Limits are modeling bounds. Recheck interfaces after every change.

## Read the mechanical design

1. The original model has feet toward negative Y and grille facing positive Z. The macro rotates a copy 90 degrees about X and raises it 32.3961 mm. The upright dimensions are 844 wide × 378 deep × 572.40 high. Air discharge toward negative Y is inferred from the grille. Verify against equipment data.
2. The independent 360 × 320 mm tower has slotted posts, rails, feet, removable cheeks, fasteners and pull handles. Aluminum with recycled content is proposed for the structure and fins, recovered copper for thermal lines and reusable metal for trays. Colors identify functions. Recycled fractions and embodied emissions need supplier data. The tower footprint excludes supports, collector overhang and access.
3. Air enters the upper louvers at negative Y. A prefilter, hollow throat, open shutters, teal honeycomb A, outlet plenum and rear blower form the capture path. A's green product branch is shut. Amber B has its air shutters closed and blower assumed idle. B's product branch is open. In a later cycle isolate, cool and switch roles. Only the first state is modeled. No continuous operation is assumed.
4. The offset six-pass fin pack would preheat a cool return stream when the exhaust is hotter. Bypass recovery otherwise. Solar radiation crosses glazing and heats the dark absorber and parallel risers between headers. Insulation limits backside losses. The pivot cradle supports the tilted collector. The pump and bypass symbol represents routing from recovery through solar heating to the selected sleeve and back. Selectors isolate A while heating B. Source temperatures cannot simply be added. Require useful heat at sufficient temperature after losses. Blowers and pump require electricity independently of the thermal collector.
5. Green pickup and branch valves lead to a common moisture separator, sample port and flanged external interface. Product may contain air and water vapor. End-to-end gas transport, purity, isolation and the required pressure gradient remain unresolved. Mineralization is external. Count durable removal only from verified stable mineral carbon after accounting for releases and lifecycle emissions.

## Independent verification

Run **Audit.FCMacro** on the default file. View → Panels → Report view displays dimensions and shape checks. It checks individual new shapes, hole topology and vertical bed separation. It does not certify assembly fit, manifold continuity, leakage, strength or clearances between every pair. Pipe routes, valve bodies, ports and jacket interfaces are solid schematic symbols with intentional overlaps. They are not fluid domains. Heater contact, gate seals, transitions, drawer travel and support loads require further design.

Run `python3 compare.py` to compare the coil envelope with a conservative projected rotor disk. The calculation subtracts the assumed rotor radius from the distance to the nearest point on the coil rectangle. The second distance is from the foremost AC plane to the back of the fins. Positive separation alone cannot predict backpressure. Measure airflow change, heat pickup and recirculation in a future CFD comparison with identical boundary conditions. Use documented fan curves, Dallas weather, humidity-dependent sorbent data, collector losses and actual auxiliary power before estimating a cycle. V1's illustrative PV calculations do not describe this thermal design. All tests here are computational geometry checks.
