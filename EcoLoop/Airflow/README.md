# EcoLoop | Airflow and leak detection study

![CAD preview](Preview.jpg)

Open **EcoLoop_Flow.FCStd** directly in FreeCAD. Press 0 for axonometric view and V then F to fit. Select a group and press Space to hide or show it. Run ViewsFlow.FCMacro and choose Cartridge cutaway to see the sheets. The preview uses the CAD geometry with the outer service panels hidden.

## Trace the design

- Most air can exit directly. Group 10 samples the edge of the assumed discharge. The hollow passage rises toward A. Gold blades change the side vent opening. Air could enter or leave that vent depending on pressure. The blue arrows in 12 illustrate the intended route only.
- A has open gates and a passive rear outlet. B represents the closed regeneration side. Orange lines symbolize the solar heating loop. Green marks a proposed CO₂ collection path. Collection alone does not establish durable storage. Switching roles would require rerouting the inlet. This model shows one cycle state.
- Purple housings in 13 are alternative refrigerant sampling points. S1 is beside the grille, S2 is low by the cabinet and S3 samples inside the duct. Group 14 shows a pair of speed probes. No sensors have been calibrated or tested.
- The frame represents reclaimed aluminum. Duct supports are conceptual. Allow for the extra footprint and removal of the duct for drawer access.

## Change one variable

Edit column B in Design. C and D show limits. B3 controls bypass angle (0 nearly closed), B8 sheet count, B11 inlet width in mm and B12 guide angle. Keep B10 at 0 for sheets. With this document active, run BuildFlow.FCMacro through Macro → Macros. Save the new document under a new name. Research and FlowStudy update upon rebuild. The macro creates a fresh assembly from the embedded condenser and settings. Manual shape changes do not carry over.

Check the math with 20 one-millimeter sheets in 160 mm. Clear fraction = (160 − 20)/160 = 87.5%. At 36 sheets it is 77.5%. This measures open area alone.

## Computational scope

Compare bare AC flow with the added duct at the same fan curve. Compare power against a dedicated fan at equal cartridge flow. Model duct and filter losses, bypass flow and changes to condenser performance. For each virtual leak scenario compare first threshold crossing at each site using the same sensor response, wind and source assumptions. Record missed detections. No actual refrigerants or equipment modifications. This geometry provides no evidence yet of leak detection, CO₂ uptake or energy savings.
