# Building the LT Guide Camera

[Project overview](README.md) · [Exploded diagram](images/04-Assembly-guide.jpg) · [USB board notes](pcb/README.md)

![The housing, nosepiece, rear lid and light shield](images/08-Four-printed-parts.jpg)

## Parts and hardware

| Qty | Part | Fit or location |
| ---: | --- | --- |
| 1 | IMX290 sensor board, lens and holder removed | Four inner holes on 28 × 28 mm centers |
| 1 | [Wide-notch USB board](pcb/README.md) and compatible sensor lead | Verify the actual cable and pinout before powering |
| 4 | M2.5 male–female hex spacers | 8 mm body, **5 mm male stud** |
| 4 | M2.5 × 0.45 hex nuts | 5 mm across flats, 2 mm thick, captured from the front |
| 4 | M2.5 × 6 mm socket-head cap screws | USB board to spacers |
| 8 | M3 heat-set inserts, 6 mm long | Four at each end of the housing. Check the insert manufacturer's bore size |
| 4 | M3 × 10 mm 90° countersunk socket screws | Nosepiece |
| 4 | M3 × 8 mm socket-head cap screws | Rear lid. A 10 mm screw can bottom out |

The rear lid has a USB-C opening only. Its round counterbores are 6.10 mm in diameter and 3.00 mm deep. A 5.50 × 3.00 mm socket head sits flush.

## Check the fit first

Print the [sensor mounting gauge](print/fit-checks/mount-check-28.stl) with the hex openings down. Try the unpowered sensor, nuts and spacers together. The original OpenAstroGuider model has 27.5 mm hole spacing. The sensor in this assembly is a 28 mm fit model. Verify all four holes on the actual PCB.

The [front insert sample](print/fit-checks/test-nose-insert.stl) includes the light-shield groove. The [rear insert sample](print/fit-checks/test-insert.stl) reproduces the flat pocket bottom. Both use a 3.60 mm bore, a 4.60 mm entrance with a 0.50 mm chamfer and 7.50 mm pocket depth. Check that the thin wall beside the front groove stays intact. The [lid sample](print/fit-checks/test-ear.stl) tests one screw recess. These four samples are optional and stay out of the camera.

## Print the four parts

Use opaque black filament at 100% scale in millimeters. Start with a 0.4 mm nozzle, 0.20 mm layers, five walls and six top and bottom layers. Keep the STL orientations.

| Part | Face on the bed | Support |
| --- | --- | --- |
| [Housing](print/housing.stl) | Nose joint with the hex openings down | Under the four flat nut seats only |
| [Lid](print/lid.stl) | Flat exterior down, USB sleeve up | Under the four circular screw seats only |
| [Nosepiece](print/nose.stl) | Broad joint face down, tube up | None |
| [Light shield](print/shield.stl) | Either flat face | None |

In Bambu Studio, start with normal automatic supports at 30°, **Remove small overhangs** on and **On build plate only** off. Try 0.20 mm top Z distance, 0.35 mm XY distance and three top interface layers. Check the preview and paint supports manually if necessary. Keep the circular groove and insert bores clear. Check that the lid's 1 mm USB sleeve prints continuously.

## Assembly order

1. **Prepare the housing.** Remove the supports and clean the nut seats, screw recesses and grooves. Install the eight M3 inserts flush and allow them to cool before fitting electronics.
2. **Seat the sensor.** With power disconnected, lower the sensor board into the rear of the housing, sensor facing the nose. Check that the PCB sits flat on the shelf and components clear the 5.10 mm recess. The reference model omits some surface components. Stop if the board rocks or flexes.
3. **Capture the nuts before fitting the nose.** Feed each spacer stud through the sensor board from the rear. Hold a nut against its seat in the front pocket and start the spacer by hand. Tighten gradually in opposite pairs. The printed ring overlaps the pocket entrances once installed.
4. **Fit the front joint.** Seat the rigid shield in the circular groove, engage the mating groove in the nose flange and install the four M3 × 10 mm countersunk screws. Check for an even seam.
5. **Mount the USB board.** Fit the sensor lead, keeping the plug and wires clear of the spacers and lid skirt. Loosely attach the board with the four M2.5 × 6 mm screws. Trial-fit the lid and USB cable, align the socket, then snug the board screws.
6. **Close the lid.** Check that the USB sleeve slides over the socket freely. Fit the four M3 × 8 mm socket-head screws and check that the heads sit flush.

![Cutaway showing the nose, sensor position and board stack. Orange indicates cut surfaces.](images/06-Cutaway.jpg)

## Check for stray light

Cap the nose with an opaque cover and connect the intended USB cable. After warm-up, fix gain, black level and exposure. Take several dark frames. Illuminate the nose joint, housing walls, rear seam and USB plug separately, recording frames with the lamp off between positions. Compare the images at the same display stretch. A repeatable change near one seam identifies where to check the fit or plastic opacity. Check focus separately on the guide scope.
