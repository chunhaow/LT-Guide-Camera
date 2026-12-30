# LT Guide Camera

A 3D-printable guide camera for a 1.25-inch telescope focuser. Four 8 mm spacers connect the IMX290 sensor board to the USB-C board. Four recessed socket-head screws secure the removable rear lid. A rigid light shield fits between the housing and nosepiece without an O-ring or foam gasket.

The housing can also fit **IMX662** and other camera modules if their board dimensions, mounting holes and sensor position match the IMX290 reference.

I recommend printing all four parts in **opaque black ABS** at 100% scale.

**[Get the 3D print profile on MakerWorld](https://makerworld.com/en/models/3866230-guide-camera-for-astrophotography#profileId-4474972)**

[Build guide](BUILD.md) · [SolidCraft assembly](cad/solidcraft/GuideCamera-28-Wide-notch.sc) · [STEP assembly](cad/step/GuideCamera-28-Wide-notch.step) · [Print files](print/) · [USB PCB](pcb/README.md) · [Gallery](images/README.md)

![Front and rear views of the LT Guide Camera, showing the nosepiece and recessed lid screws](images/01-Front-and-rear.jpg)

## Before you build

The reference board measures **38.3 × 38.3 mm**. Its four inner mounting holes form a **28 × 28 mm** square centered on the sensor. The housing has fixed 28 mm mounts, while the USB board accepts either 27.5 or 28 mm spacing.

Try the [28 mm mounting gauge](print/fit-checks/mount-check-28.stl) before printing the enclosure. Check that the components and cable have room, and verify the module’s USB pinout before connecting power.

The USB board has a 15.5 mm notch for an offset or centered sensor connector. Check the [connector and board thickness notes](pcb/README.md) before ordering a PCB. The images are CAD renders. Physical fit, electrical operation, focus and light exclusion still need testing on a build.

## Files

| Model | SolidCraft source | STEP | Print one |
| --- | --- | --- | --- |
| Complete assembly | [Assembly](cad/solidcraft/GuideCamera-28-Wide-notch.sc) | [Assembly](cad/step/GuideCamera-28-Wide-notch.step) | — |
| Housing | [Housing](cad/solidcraft/housing.sc) | [Housing](cad/step/housing.step) | [housing.stl](print/housing.stl) |
| Rear lid | [Lid](cad/solidcraft/lid.sc) | [Lid](cad/step/lid.step) | [lid.stl](print/lid.stl) |
| Nosepiece | [Nose](cad/solidcraft/nose.sc) | [Nose](cad/step/nose.step) | [nose.stl](print/nose.stl) |
| Rigid light shield | [Shield](cad/solidcraft/shield.sc) | [Shield](cad/step/shield.step) | [shield.stl](print/shield.stl) |
| USB board | [Fabrication files](pcb/README.md) | [Bare](cad/step/USB-board.step) · [Populated](cad/step/USB-board-populated.step) | — |

Open the complete assembly in SolidCraft for the **Assembly order** and **USB board access** exploded views. The **Wide notch and connector board** view shows the cable opening. The assembly embeds the board and spacer models. The individual part files are independent copies for editing.

## Assembly overview

![Exploded assembly with the four captive hex nuts, sensor board, spacers, USB board and rear lid](images/04-Assembly-guide.jpg)

The housing is 65 mm in diameter. The nosepiece projects 28.50 mm beyond the shoulder and has a 31.74 mm outer diameter and 26.74 mm clear bore. The continuous shelf supports the sensor PCB around the optical cavity. A printed ring spans the front joint, and a skirt and USB sleeve shield the rear opening.

[Cutaway](images/06-Cutaway.jpg) · [Rear lid removed](images/07-Lid-removed.jpg) · [USB board detail](images/10-USB-board-detail.jpg) · [Hardware and assembly order](BUILD.md)

## Credits

This design draws on [bradstamm’s IMX290 housing](https://www.thingiverse.com/thing:5545763) and [OpenAstroGuider](https://github.com/OpenAstroTech/OpenAstroGuider) by OpenAstroTech. OpenAstroGuider material carries a [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) noncommercial license. See [source credits and changes](ATTRIBUTION.md) for details.
