---
status: coming-soon
---

# Aircraft setup: Control Trim

Where each control should be to hold a steady straight line at an airspeed and line angle you choose, worked out from this aircraft's usual. How the trim changes with power alone is under **Thrust Lines**.

## Choosing the line
Choose an **airspeed** and a **line** (vertical up, 45° up, horizontal, 45° down, vertical down), upright or inverted. The page opens on the line your trimming method trims on: **horizontal** for a conventional trim, at your trim speed; **vertical down** for gravity neutral.

## The tiles
For each control, the receiver output it needs to hold that line, for each servo, with its **neutral** below: the receiver output where the control sits when the aircraft flies straight with no load and no power effect, the trim the fit found (the median over the usual flights). Check it on your radio's servo monitor.

**Let go, rests at** is where the stick springs back to when you let go of it: its centre with the radio's trim and whatever your mixes add at that throttle (half throttle, or your level throttle for a conventional trim). Your stick's centre is more repeatable than anything you hold, so it shows as a sharp peak in the log. Where you never clearly let go of a stick, there is none.

For a conventional trim the elevator tile also gives the **level trim** at your trim speed and how far the chosen line is from it. The gap from the level trim is what the line needs beyond your trim: down thrust on the uplines, a throttle-to-elevator mix on the downlines, a push inverted. At any other speed the level line itself needs more or less than the trim.

The **throttle** tile gives the throttle the line needs, in % and in µs between the idle and full throttle seen in flight, estimated from the throttle you held on your steady lines (see below), and what you held there at that speed when you did.

## The chart
The chart runs round a loop: from level inverted, through vertical down, level and vertical up, back to level inverted. The lines are the fit for the elevator, aileron and rudder, as % of the stick from its centre (+ is up elevator, right aileron, right rudder; hover for the µs). They are drawn everywhere: solid where your usual flights held the chosen speed on that line, dotted where they did not, and faint where the line cannot hold that speed at all. The open circles are what you held there (the middle value, with the middle half of the samples as a bar), the diamonds the throttle you held and the dashed orange line the estimated throttle, both on the right-hand axis. The dotted vertical line is the line chosen.

Each flight's circles are moved to your usual trim, since the trims differ from flight to flight, and corrected to a perfectly straight line: a line is rarely flown quite straight, and the end of a fast downline is already pitching into the pull-out, which takes more elevator than the line itself.

For a conventional trim the slider starts at your trim speed, a dashed blue line marks the elevator at the level trim, and the hover says how far each point of the curve is from it.

The control positions come from the aircraft's usual: the elevator for the lift the line needs (none on a vertical line, negative inverted) and the elevator, rudder and aileron for the thrust minus drag along the line. Against flown lines they were within about 1% of the stick (5 µs) on level lines and uplines, upright and inverted, and about 2% on downlines. They assume sea-level air and no sideslip; speeds well outside the ones you fly are an extrapolation.

## Lines that cannot hold their speed
A downline steeper than the aircraft's drag at idle can stop speeds up whatever you do, and an upline slower than full power can hold slows down. The controls that keep such a line straight are still worked out, with the thrust minus drag that idle (or full) gives instead of what holding the speed would need: it changes the elevator only a little. A note under the chart says so when the chosen line is one of them.

## The throttle estimate
The throttle is estimated from the throttle you held on steady lines of each angle and speed in your usual flights: FCScore fits the thrust minus drag as the throttle squared times a thrust that falls off with the airspeed, less a drag that grows with the square of the speed, and reads off the throttle each line needs. Beyond idle and full it stays at idle or full. It is rough (within about 10% of the throttle held on the lines it was checked on), and needs lines at more than one angle; until your flights have them there is no estimate.

## Sticks with two servos
When a stick drives two servos (an aileron servo in each wing), each servo's neutral is listed with the **trim split** (how far the two sit apart at the trim), **first moves more** (+10% is the first moving 10% more than the second, both ways) and the **differential** (how much more one moves one way than the other). Moments when the two leave their usual link, mostly a spin mode raising both ailerons and snaps, are left out of every number.
