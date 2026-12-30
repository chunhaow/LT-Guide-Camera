# Wide-notch USB-C board for the LT Guide Camera

[Camera overview](../README.md) · [Gerbers and drills](OAGv3-USB-27.5-28mm-wide-notch-Gerbers.zip) · [BOM](BOM.csv) · [Pick and place](Pick-and-place.csv) · [Bare STEP](../cad/step/USB-board.step) · [Populated STEP](../cad/step/USB-board-populated.step)

![Detail of the wide-notch USB board and its connector](../images/10-USB-board-detail.jpg)

## Ordering a prototype

Use **[OAGv3-USB-27.5-28mm-wide-notch-Gerbers.zip](OAGv3-USB-27.5-28mm-wide-notch-Gerbers.zip)** for PCB fabrication. It contains the copper, masks, silkscreen, routed profile and Excellon drills. The board still has the original v1.0 silkscreen. Use the ZIP filename to distinguish revisions.

1. **Confirm board thickness with the socket supplier.** The camera CAD uses a **1.60 mm** PCB. The drawing for the listed [C709026 USB-C receptacle](https://item.szlcsc.com/746814.html) shows a **1.00 mm** recommended PCB layout. Check tab and pin reach on a sample before ordering a batch. Changing board thickness also changes socket height relative to the lid.
2. **Check the fabrication preview.** Look for one closed outer profile with the top notch, one closed internal window, four plated mounting holes and the plated USB-C slots. The reference connector model overlaps the slot edges by about 0.0021 mm³ in total. Its tabs differ from the part drawing. The USB-C footprint and slot geometry are unchanged from the original export.
3. **Review assembly data.** The BOM and placement data retain the original UTF-16 tab-separated format and component locations. They include the HEATER and SWITCH headers. The camera lid has only a USB opening. Verify the actual lead, mating plug, orientation and pinout before applying power.

The STEP files use the camera's assembly coordinates. The populated model includes connector geometry from the OpenAstroGuider v3.1 reference. Mechanical checks exclude the sensor cable and mating plug. The board has not been electrically tested as part of this design.

## Connector clearance

Viewed from the component side, the notch extends from X = −9.50 to +6.00 mm and down to Y = 9.70 mm. The lower corners have a 1 mm radius. This leaves a 2.70 mm strip of PCB between the notch and the internal window, with 2.10 mm of continuous bottom copper across the strip.

| IMX290 connector position | Center in mm | Minimum nominal gap |
| --- | --- | ---: |
| Original offset | X = −3.55, Y = 12.80 | 0.745 mm |
| Centered | X = 0, Y = 12.80 | 0.750 mm |

These gaps use the 10.0 × 4.7 mm connector body projected through the opening. The opening also covers intermediate positions.

![Offset and centered sensor connectors overlaid on the board opening](Connector-clearance.png)

## Mounting pattern

The four 3.20 mm plated mounting holes sit on a 27.75 mm square. An M2.5 screw on either a 27.5 or 28 mm square has about 0.17 mm minimum nominal radial clearance. Center the external USB-C socket in the lid before tightening. The [camera housing](../print/housing.stl) has a fixed 28 mm pattern.

![Mounting clearance for both spacer patterns](Mounting-clearance.png)

[View the populated board in the housing](../images/USB-access.png)

## Reproduce the fabrication files

This revision was made directly from OpenAstroGuider's Gerber and Excellon data. There is no editable EasyEDA or KiCad project in this package. The [Python script](rebuild.py) adjusts the mounting holes, pads and mask openings, then updates the routed profile and bottom copper plane. The original signal routing and connector locations are retained.

Download the [original OAGv3 board 1.0 Gerber ZIP](https://github.com/OpenAstroTech/OpenAstroGuider/blob/9022d502516390c503c48b1c05c68f4c19c2f9a3/PCB/Gerber_PCB_OAGv3%20board_1.0_2023-12-06.zip) and save it as `original.zip` in the project root. These commands use only the Python 3 standard library.

```sh
# Verify all 11 files against the included fabrication ZIP.
python3 pcb/rebuild.py original.zip

# Write the generated layers to a new ZIP for inspection.
python3 pcb/rebuild.py original.zip --output rebuilt.zip
```

The script checks the original archive's SHA-256 before applying the changes. The output path must be new. See [source credits and changes](../ATTRIBUTION.md) for the upstream terms.
