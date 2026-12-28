# Fitting the logger in your model

How and where you fit a logger is your choice and your responsibility. It must not harm the model's radio, electrics or stability. A logger with a small battery usually weighs under 100 g. Power circuits such as an SBEC can change the magnetic field and affect the receiver and servos.

!!! warning
    Flight test a new installation in an inexpensive model with a similar setup before fitting it in your best one.

## Examples

In one 2 m F3A installation the logger is mounted on a strip of balsa strapped to the flight batteries, long enough to hold the sensors clear of the batteries near the centre of gravity. It is powered by a 180 mAh 2S LiPo through a 3 A SBEC giving the 5 V the autopilot needs. It moves easily between models and the SD card is easy to reach. A level calibration made on a strap like this is unlikely to repeat exactly; see [calibration](build.md#4-calibrate).

![Logger strapped to the batteries](images/inside-model.jpg){ width="600" }

![Powered by a small LiPo](images/lipo-powered.jpg){ width="600" }

A variant is powered from a spare receiver channel through the same SBEC, which saves a battery. It is riskier, because the autopilot can affect the receiver over the power wires.

![Powered from a spare receiver channel](images/rx-powered.jpg){ width="450" }

A more permanent installation:

![A permanent installation](images/permanent-installation.png){ width="600" }
