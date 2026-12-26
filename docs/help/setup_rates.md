---
status: coming-soon
---

# Aircraft setup: Rates

What full stick gives you in each of your radio's flight modes, and whether that suits the flying you use the mode for. It puts together the rates in your radio's file and what your flights say about the aircraft.

## Reading your radio
**Read your radio's rates** takes the model's `.bin` file from a FrSky Ethos radio: connect the radio to the computer and look in its models folder. So far only files saved by Ethos 1.6.8, for aeroplanes, can be read; any other is refused, with the reason. The file must be for the aircraft chosen in the bar at the top.

The file is read in your browser and not uploaded. Only its settings are kept, in this browser: **Remove** forgets them. FCScore never changes the file. After you change a rate, save the model and choose the file again. The KE Mixing and Thrust Line pages use the same file.

## Each flight mode
Modes with the same rates share a card. Modes that leave a stick out, such as a motor cut or part of a snap, are not shown. The numbers are for full stick at your usual speed on lines, shown at the top:

- **Aileron**: the throw, and the roll rate it gives.
- **Elevator**: the throw, and the load a full pull or push holds.
- **Rudder**: the throw, and the slowest speed at which it holds a steady knife edge.

Throws are in % of 500 µs of receiver output. Where a control moves further one way than the other both are given, and the shorter side counts.

## Used for
Choose what you use a mode for, and its card says what suits it (green tick) and what to look at (yellow triangle):

- **Lines and rolls**: roll rate, enough elevator for corrections, and how slow a knife edge it holds.
- **Slow knife edge**: whether the rudder holds one at about 16 m/s.
- **Loops**: whether the elevator flies a loop of 50 m radius with some to spare.
- **Rolling loops**: the same, and the rolls full aileron gives in one loop. A rolling loop also takes far more rudder than a line. FCScore can't yet say how much, so the card only gives the throw: if you reach the end of the stick, raise the rudder rate.
- **Rolling circles**: the rolls full aileron gives in a circle of 70 m radius, and whether the rudder is enough for the knife edge parts.

A rate that is higher than you need is not wrong, but a lower one makes the control finer.

## A control that moves further one way
If a control moves further one way than the other in every mode, a line under the cards says so. That comes from the output's limits and centre on the radio. It is worth checking unless you set it so. Make sure the servo and linkage have room before you raise a limit.

## How sure it is
Checked against one aircraft's logs, the roll rates and loads were within about 10 to 20% of what was flown. Treat the advice as a starting point: change one thing at a time, and try it at a safe height.
