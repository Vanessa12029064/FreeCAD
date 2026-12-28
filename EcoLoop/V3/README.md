# EcoLoop V3 | Compare removable sorbent inserts

![Cutaway from CAD geometry](Cutaway.jpg)

Open **EcoLoop_V3.FCStd** directly. Press V then F to fit. If colors or transparency are missing, download **ViewsV3.FCMacro**, keep V3 active and use Macro → Macros → User macros location → … to select its folder. Execute it and select Cutaway. Use Save As for your local copy. Macros require FreeCAD, not a standalone Python interpreter.

[Assembled](Assembled.jpg) · [Exploded](Exploded.jpg) · [PEI study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12728659/)

## What changed

The condenser is an upright copy. The original drawing's Y direction becomes vertical. The 360 × 320 mm tower beside it retains two drawer positions. Each insert now holds 20 parallel sheets, with individual placements and a nominal PEI weight percentage. Side inspection windows, clips, two insulated pipe sections, a bypass selector, a product sampling cell and purple sensor locations are included. The recycled aluminum frame and recovered copper lines remain material proposals. No vacuum equipment is assumed.

In the displayed state, independent ambient air enters A through the front filter and open damper, crosses the teal layers and leaves through the rear fan. Its collection branch is closed. B has closed air dampers and an open collection branch. The orange loop represents AC preheating when useful, solar heating and transfer to the amber drawer. The bypass is intended to avoid cooling an already hot return. Purple ports indicate proposed upstream and downstream temperature, humidity, pressure and CO2 readings, bed temperatures, loop temperatures and product CO2. They provide no measurements. The green line ends at an external processing interface. Durable storage still requires verified mineralization and a net emissions balance.

## Reproduce a comparison

1. Open **Research** in the tree. Rows 2–4 summarize the paper. Rows 10–14 describe the built geometry. The two insert options occupy the same 240 × 160 mm opening. The numbers are snapshots.
2. Open **Design**. Change yellow-green column B, commit the cell and execute **BuildV3.FCMacro** with V3 active. Each execution generates a separate document. Save under a fresh name. C and D give modeling limits. Manual shape moves do not transfer. The builder also accepts a default V2 or the original Solar_AC_Unit file.
3. Set B10 to 1 for the original honeycomb or 0 for sheets. For a first geometry study, keep B9 at 1 mm and compare B8 at 12, 20 and 28 sheets. Use the same inlet area and depth each time. B2 sets honeycomb pitch, B6 sets depth. Run **AuditV3.FCMacro** on the newly built model. View → Panels → Report view shows results.
4. For a separate material study, hold geometry constant and change B7 to 30, 40 or 50. Only the sheet labels, PEIwtPercent and study metadata change. A nominal weight percentage describes polymer mass fraction, not a geometric thickness. No physical performance is assigned. At 35 °C higher loading can improve long-duration uptake. The 40% default is a comparison case. The paper used PEI on ePTFE/silica. The particular dimensions, contacts and sheet spacing in this design are assumptions.
5. To vary collector area, change B5 from 600 to 450 mm. Compare Research D12, the actual absorber area excluding the frame. B1 is tilt. If using the existing thermal spreadsheet, copy D12 into Thermal B2 manually. Irradiance must refer to the tilted surface. That worksheet estimates warm-up only.
6. B3 controls fin pitch and B4 controls the housing gap. ViewsV3 offers HR00 without recovery, HR01 lateral, HR02 upper and HR03 downstream. The alternative positions omit unrerouted plumbing and the elevated option omits its stand. Compare projected clearance first. CFD would be needed to evaluate backpressure and heat recovery. The display macro restores the first recorded positions when changing views.

## Verify by hand

For N sheets of thickness t in mm, each clear gap is (160 − Nt)/(N + 1). Open fraction is (160 − Nt)/160. The exposed broad faces total 2 × N × 240 × depth in square mm. For hexagons the opening area is the count times √3/2 times the squared across-flat width. The channel-wall area equals the total internal perimeter times depth. Solid volumes describe the geometric envelope of the medium, excluding flow passages. Internal microscopic pores, support mass and coating area are unknown.

| Default insert | Open fraction | Geometric contact area per drawer |
|---|---:|---:|
| 20 sheets | 87.50% | 1.152 m² |
| 149 hexagonal channels | 67.76% | 0.880 m² |

Neither number establishes lower pressure drop or higher working capacity. The paper's release peaks followed uptake at 5 °C and 80% RH and heating in flowing nitrogen. They cannot establish regeneration at Dallas conditions. Compare recovered CO2 and total purchased energy at equal recovery before claiming a benefit from AC heat.

## Verification limits

Headless FreeCAD reopened the default file, checked 166 non-AC shape features and exercised seven display states. Test rebuilds included 12 sheets at 30%, 28 at 50%, and the legacy hexagonal core. Those combined edits checked software behavior only. The audit checks individual shape validity, fin count and selected insert dimensions. It does not establish full collision clearance, mechanical fit, sealing or gas continuity. Sensors and routes are solid symbols with intentional intersections. Rendered previews omit transparent layers in assembled and cutaway views and show them opaque when exploded. Computational concept only.
