# Building a logger

This page follows a build with a Holybro Pixhawk 4 Mini, but the steps are the same for any controller that runs ArduPilot. The screenshots are from an older version of Mission Planner, so what you see may differ a little.

## 1. Wire it up

Plug the GPS and power module into the flight controller. Mount the controller and the GPS pointing the right way; if you can't, ArduPilot's [board orientation](https://ardupilot.org/plane/docs/common-mounting-the-flight-controller.html) setting (`AHRS_ORIENTATION`) corrects for it.

## 2. Install the firmware

Install [Mission Planner](https://ardupilot.org/planner/docs/mission-planner-installation.html), then load the **standard ArduPlane** firmware for your board. Some boards, including the Pixhawk 4 Mini, arrive with other firmware and need ArduPilot [loaded first](https://ardupilot.org/planner/docs/common-loading-firmware-onto-pixhawk.html).

!!! note
    Use standard ArduPlane, not a custom black box build. See [why](../instructions/scoring/logger_setup.md#arming).

Connect the board by USB, choose its COM port at the top right (or AUTO), then select *Setup*, *Install Firmware* and the plane picture.

![Install Firmware in Mission Planner](images/install-firmware.png)

![Choosing the plane firmware](images/choose-plane.png){ width="500" }

If asked, unplug the board and plug it in again.

![Mission Planner asking to replug the board](images/choose-board.png){ width="500" }

When the progress bar has finished, select the COM port again and press *Connect*. On the *Data* tab the artificial horizon should move as you move the board.

## 3. Set the parameters

Follow [Setting up your ArduPilot logger](../instructions/scoring/logger_setup.md#recommended). It covers what to log, and arming the board from power-on.

## 4. Calibrate

A logger needs only its accelerometers and compass calibrated. There are no servos, ESC or transmitter to set up, and no tuning. While the board is armed it refuses calibrations, so set `ARMING_REQUIRE` to `1` first and back to `0` when you have finished ([arming](../instructions/scoring/logger_setup.md#arming)).

**Compass.** Wait for a 3D GPS fix, then in Mission Planner choose *Setup*, *Mandatory Hardware*, *Compass*, *Onboard Mag Calibration*, *Start*, and turn the unit through many attitudes until it finishes. It is best done with the unit installed in the model, or with the flight battery held in the same relative position.

**Level.** This is the one that matters most. With the logger fixed in the model, set the model in flying attitude (wings level with a spirit level, pitch 0 to 1.5 degrees nose up), then calibrate the accelerometer level (*Accel Calibration*, the level button). A level error shows as the whole flight tilted, and costs marks for flying off level. Within 1 degree is achievable.

**Gyros** are calibrated by ArduPilot at every power-up. Keep the model still and out of the wind for 10 to 20 seconds after switching on.

ArduPilot's [calibration guide](https://ardupilot.org/plane/docs/starting-up-and-calibrating-arduplane.html) has the details.

## Moving one logger between models

The level calibration holds only while the logger sits in the same position in the model, so a permanent mount or an exact socket works much better than strapping it to the battery. To share a logger, either give each model an identical mount set level to the same accuracy, or calibrate it in each model, save the parameters for each, and load the right set when you move it.
