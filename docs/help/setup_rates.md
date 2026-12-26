---
status: coming-soon
---

# Aircraft setup: Rates

What full stick gives you in each of your radio's flight modes, and whether that suits the flying you use the mode for. It puts together the rates in your radio's file and what your flights say about the aircraft.

## Reading your radio
The radio's model file is one of the aircraft's settings: under **Planes**, press the pen on the aircraft's card, choose the file beside **Radio file** and save. This page, KE Mixing and Thrust Line all use it. Connect the radio to the computer and look for the file here:

- **FrSky Ethos**: the model's `.bin` file in the radio's models folder, for aeroplanes, saved by Ethos 1.5.13, 1.5.18, 1.6 or 26.1 to 26.2 (a few releases in between are not read).
- **EdgeTX**: the model's `.yml` file in the `MODELS` folder of the SD card, saved by EdgeTX 2.10 to 2.12.

Any other file is refused, with the reason. Spektrum and Jeti files are refused for now, because how far their mixes move a servo has not been checked.

How sure the reading is depends on the radio, and the settings say so under the file:

| Files from | Checked against |
| --- | --- |
| Ethos 1.6.5 to 1.6.8 | a flight log from the same aircraft, and FrSky's radio simulator |
| other Ethos versions | FrSky's radio simulator only |
| EdgeTX | EdgeTX's own mixer only |

Without a flight log behind it, compare a servo or two with your radio's output screen before you change a mix. A model that uses something the page can't work out, such as a knob or a sensor that sets a mix, has that chart or number left out instead of guessed.

The file is read in your browser and not uploaded. Only its settings are kept, in this browser: **Remove** forgets them. FCScore never changes the file. It is not on your other devices until you choose it there too. After you change the radio, save the model and choose the file again.

## The flight mode table
Each row is a flight mode, with the travel full stick gives each control, in % of 500 µs of receiver output. Two numbers are its travel each way, where they differ. A dash is a control the mode leaves out, such as in part of a snap. Modes where no stick moves anything are not listed.

## Used for
Tick what you fly in each mode; a mode can have several. The KE Mixing and Thrust Line pages then draw the mixes of the mode you use for knife edge or lines. You can look at another mode there without changing the table.

A mode with advice shows a green tick when it suits what you fly in it and a yellow triangle when there is something to look at. Click its name to open the row:

- **Lines and rolls**: roll rate, enough elevator for corrections, and how slow a knife edge it holds.
- **Knife edge**: whether the rudder holds one at about 16 m/s.
- **Loops**: whether the elevator flies a loop of 50 m radius with some to spare.
- **Rolling loops**: the same, and the rolls full aileron gives in one loop. A rolling loop also takes far more rudder than a line. FCScore can't yet say how much, so the row only gives the throw: if you reach the end of the stick, raise the rudder rate.
- **Rolling circles**: the rolls full aileron gives in a circle of 70 m radius, and whether the rudder is enough for the knife edge parts.

Snaps, spins, stall turns and take-off have no advice. A rate that is higher than you need is not wrong, but a lower one makes the control finer.

## The graphs
An open row shows what full stick, held, gives at each airspeed, by the shorter side of each control:

- **Load at the bottom of a loop**, in g.
- **Loop radius at the bottom**. Gravity takes 1 g of the load there, so it is the widest part of the loop: 4 g bends the path with 3 g. At the top the same load flies a tighter loop.
- **Roll rate**, in degrees a second.

The dotted line is your usual speed on lines. A dashed curve asks for more lift than your flights have reached, so the wing may stall first.

## A control that moves further one way
If a control moves further one way than the other in every mode, a line under the table says so. That comes from the output's limits and centre on the radio. It is worth checking unless you set it so. Make sure the servo and linkage have room before you raise a limit.

## How sure it is
Checked against one aircraft's logs, the loads in loops were within about 10% of what was flown and the roll rates within about 20%. Treat the advice as a starting point: change one thing at a time, and try it at a safe height.
