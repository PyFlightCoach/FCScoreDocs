# Aircraft setup: Control Trim

## Neutrals
Each stick's **neutral** is the receiver output (µs) where the control sits when the aircraft flies straight with no load and no power effect: the trim the fit found, the median over the usual flights. Check it on your radio's servo monitor. The **trim** below it is the same as a stick command, in % of the stick's half throw, from where you hold the stick most of the flight. **Throttle range** is the idle and full throttle output seen in flight. The trim the aircraft needs when you change power is under **Thrust Lines**.

**Let go, rests at** is where the stick springs back to when you let go of it: its centre with the radio's trim and whatever your mixes add at that throttle (half throttle, or your level throttle for a conventional trim). Your stick's centre is more repeatable than anything you hold, so it shows as a sharp peak in the log. Where you never clearly let go of a stick, there is none. For a conventional trim the elevator tile also shows the **level trim** at your trim speed.

## Where the trims should be
Choose an **airspeed** and a **line** (vertical up, 45° up, horizontal, 45° down, vertical down), upright or inverted. The tiles show the receiver output each control needs to hold that line steady, for each servo, with its neutral below, and the **throttle** you flew holding that speed on that line.

The chart runs round a loop: from level inverted, through vertical down, level and vertical up, back to level inverted. The lines are the fit for the elevator, aileron and rudder, as % of the stick from its centre (+ is up elevator, right aileron, right rudder; hover for the µs): solid where your usual flights held the chosen speed on that line, dotted where it is an extrapolation. The open circles are what you held there (the middle value, with the middle half of the samples as a bar), and the diamonds the throttle you held, on the right-hand axis. Each flight's circles are moved to your usual trim, since the trims differ from flight to flight, and corrected to a perfectly straight line: a line is rarely flown quite straight, and the end of a fast downline is already pitching into the pull-out, which takes more elevator than the line itself. The dotted vertical line is the line chosen.

For a conventional trim the slider starts at your trim speed, a dashed blue line marks the elevator at the level trim, the elevator tile says how far the chosen line is from it, and the hover says the same for each point of the curve. The gap from the level trim is what the line needs beyond your trim: down thrust on the uplines, a throttle-to-elevator mix on the downlines, a push inverted.

The control positions come from the aircraft's usual: the elevator for the lift the line needs (none on a vertical line, negative inverted) and the elevator, rudder and aileron for the power that holds the speed. Against flown lines they were within about 1% of the stick (5 µs) on level lines and uplines, upright and inverted, and about 2% on downlines. They assume sea-level air and no sideslip; speeds well outside the ones you fly are an extrapolation.

The throttle is not worked out: it is what you flew while holding that speed (within 1 m/s per second) on steady lines of that angle, in your usual flights (wings level, so no knife edge). Where you never held a speed on a line, such as an upline faster than the aircraft can hold or a downline slower than it falls, there is no throttle point.

## Sticks with two servos
When a stick drives two servos (an aileron servo in each wing), each servo's neutral is listed with the **trim split** (how far the two sit apart at the trim), **first moves more** (+10% is the first moving 10% more than the second, both ways) and the **differential** (how much more one moves one way than the other). Moments when the two leave their usual link, mostly a spin mode raising both ailerons and snaps, are left out of every number.
