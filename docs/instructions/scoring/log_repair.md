# Repairing a Log

Now and then a logger loses track of the aircraft. The position is still about right, but the heading or attitude in the log is wrong, sometimes by a lot, and for anything from a few seconds to minutes. The flight then looks strange and its scores mean little.

FCScore checks every new ArduPilot BIN file for this. When it clearly happened, the flight is worked out again from the GPS and motion sensor readings in the same log, and you choose which version to score.

AcroWRX files cannot be checked.

## What you see { #check }

The check runs in your browser while the file loads, and takes a second or two. If the log is good you see nothing, and nothing has been sent anywhere. Most logs are good.

If the log looks doubtful, FCScore's server checks it fully. That takes about ten seconds, or longer when others are checking logs too, and you can carry on with the box meanwhile. You need to be logged in for this.

If the logger clearly lost track of the flight, a notice says for how long. It stays on the box, manoeuvres and results pages until you have chosen:

1. Press **Compare**. Your log and the repaired flight are shown side by side, over the part that went wrong. The wrong part of your log is orange. Drag the slider or press play to move through it.
2. Press **Use the repaired flight** or **Use my log**.

The repaired flight keeps the box you set. If FCScore had already found the manoeuvres, it finds them again and scores the flight again. If you had split the flight yourself, your splits are kept: check them around the part that was wrong.

You can't upload the flight until you have chosen.

Only a clear fault is repaired. An error of a few degrees is left alone, because the check cannot be sure of it.

### When the log can't be repaired { #lost }

A repair needs two motion sensors that agree. If your logger has only one, the notice says that the flight was lost and, where the log shows it, the probable cause. The part that went wrong will score badly.

FCScore checks up to ten doubtful logs an hour for each pilot, one at a time. If a check fails, press **Try again**.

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

A log without those readings can't be checked, and you see no notice. The same goes for a log with more than 40 minutes from take-off to the last landing, so switch the logger off between flights. Many loggers do not record the motion sensors. Add 128 to `LOG_BITMASK`: the common setting 1029 becomes **1157**. See [Recommended settings](logger_setup.md#recommended). It only helps flights recorded after the change.
