# Aircraft setup: Control Trim

## Neutrals
Each stick's **neutral** is the receiver output (µs) where the control sits when the aircraft flies straight with no load and no power effect: the trim the fit found, the median over the usual flights. Check it on your radio's servo monitor. The **trim** below it is the same as a stick command, in % of the stick's half throw, from where you hold the stick most of the flight. **Throttle range** is the idle and full throttle output seen in flight. The trim the aircraft needs when you change power is under **Thrust Lines**.

## Where the trims should be
Choose an **airspeed** and a **line** (vertical up, 45° up, horizontal, 45° down, vertical down), upright or inverted, and the tiles show the receiver output each control needs to hold that line steady, for each servo, with the difference from its neutral. The table below gives every line at that airspeed; click a line to show it in the tiles.

It comes from the aircraft's usual: the elevator for the lift the line needs (none on a vertical line, negative inverted) and the elevator, rudder and aileron for the power that holds the speed. Against flown lines it was within about 1% of the stick (5 µs) on level lines and uplines, upright and inverted, and about 2% on downlines. It assumes sea-level air, no sideslip and a typical throttle for each line (100% vertical up, 90% at 45° up, 75% level, 50% at 45° down, 40% vertical down), which moves the elevator by only a few µs. Speeds well outside the ones you fly are an extrapolation.

## Sticks with two servos
When a stick drives two servos (an aileron servo in each wing), each servo's neutral is listed with the **trim split** (how far the two sit apart at the trim), **first moves more** (+10% is the first moving 10% more than the second, both ways) and the **differential** (how much more one moves one way than the other). Moments when the two leave their usual link, mostly a spin mode raising both ailerons and snaps, are left out of every number.
