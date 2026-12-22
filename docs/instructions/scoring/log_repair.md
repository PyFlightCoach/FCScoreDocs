# Repairing a Log

Now and then a logger loses track of the aircraft. The position is still about right, but the heading or attitude in the log is wrong, sometimes by a lot, and for anything from a few seconds to minutes. The flight then looks strange and its scores mean little.

FCScore can check for this and, when it clearly happened, work the flight out again from the GPS and motion sensor readings in the same log.

This is for ArduPilot BIN files. AcroWRX files cannot be checked.

## Checking a log { #check }

You need to be logged in.

1. Choose **Create** in the **Flight** menu and pick your BIN file, as described in [Loading Flight Data](load_flight_data.md).
2. If the flight looks wrong, press **Check and repair this log**. It takes about ten seconds, or longer when others are checking logs too.
3. Read the answer, then carry on to the box as usual.

Nothing happens to your flight unless you press the button. The answer is one of these:

| Answer | What it means |
| --- | --- |
| The logger lost track of the flight | The flight was repaired. FCScore says how long the logger was wrong, by how much, and how accurate the repaired flight should be. Turn off **Score the repaired flight** to use your log as it was. |
| Your log looks fine | Nothing was changed. If the scores still surprise you, the cause is something else: check the box and the manoeuvre splits. |
| We couldn't work this flight out well enough | The readings in the log are not good enough to say whether it is right or wrong, often because GPS reception was weak. Nothing was changed. |
| This log doesn't hold what the check needs | See [What the log must contain](#needs). Nothing was changed. |

Only a clear fault is repaired. An error of a few degrees is left alone, because the check cannot be sure of it.

You can check ten logs an hour, one at a time.

## How a repaired flight is marked { #marked }

A repaired flight counts like any other: it can be uploaded, enter competition rounds and hold records. Everyone who sees its score also sees that the log was repaired:

- The flight's own pages, the leaderboards and the lists of flights say **Repaired log**.
- Competition results show an **R** beside the score, with a line below the table that explains it. The public results and the printed sheet do the same.

The mark cannot be taken off. The log file stored with the flight is your own, as you loaded it.

## Why it happens, and how to stop it { #causes }

When the log shows the probable cause, FCScore tells you. These are the two common ones.

**Older firmware.** ArduPlane before version 4.6.0 can set its heading from the direction of travel over the ground while the aircraft is in a steep dive, where that direction says little about the heading. The heading can then stay wrong for much of the sequence. Update the logger to 4.6.0 or later.

**The compass.** A compass that is badly calibrated, or close to the motor, the battery or power wires, gives the logger a wrong heading. Move it away from them and calibrate it again. See [Compass problems](logger_setup.md#b4).

## What the log must contain { #needs }

The check needs the motion sensor readings (`IMU` messages) and the GPS, and a repair needs an autopilot with two motion sensors, because the second one has to agree with the first.

Many loggers do not record the motion sensors. Add 128 to `LOG_BITMASK`: the common setting 1029 becomes **1157**. See [Recommended settings](logger_setup.md#recommended). It only helps flights recorded after the change.
