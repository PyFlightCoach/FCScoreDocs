# Aircraft setup: My Planes

From the stick inputs in your logs, FCScore works out what your aircraft needs: where its CG is, how its thrust line behaves, what your knife-edge mixes should be and how its wing lifts. Over several flights of the same aircraft its **usual** setup builds up, setup changes show, and each new flight is compared with the usual.

The setup has six pages: **My Planes** (this one), **Control Effectiveness**, **Control Trim**, **Knife-Edge Mixing**, **Thrust Lines** and **Aerodynamics**. The other five show the aircraft chosen in the bar at their top. Press a **?** on any page for what a number or chart means.

## Getting started
1. **Add an aircraft** with a name you will recognise, and say how you trim it (see **Trim styles** below). Give its **flying mass** (kg) and **wing area** (dm²) if you know them: they only set the scale of the lift and side-force plots.
2. **Label your flights** with the aircraft they were flown with. **Show the flights** lists those without one; where FCScore can tell (the same receiver channels and a similar fit) it suggests one, and **Use every suggestion** accepts them all. A suggestion with a warning sign matches the channels but not the fit: check it.
3. **Work out the missing setups.** New uploads get their setup worked out as they are uploaded. Older flights need it once, and again when FCScore changes how it is worked out: FCScore downloads each flight's log in turn (a few seconds a flight). Keep the Setup pages open until it finishes.

## Trim styles
Pilots trim the elevator one of two ways, and the Control Trim, Knife-Edge Mixing and Thrust Lines pages measure from the one you choose for each aircraft (on its card here):

- **Conventional** (most pilots): the elevator is trimmed for hands-off upright level flight. Down thrust then keeps the uplines straight, down elevator at low throttle (a throttle-to-elevator mix) keeps the downlines straight, and down elevator with rudder (a rudder-to-elevator mix) takes the level flight's up trim out in knife edge. The pages measure from the **level trim** at your **trim speed**: the airspeed of your usual level lines, or one you type on the card.
- **Gravity neutral**: the elevator is trimmed on a vertical downline, where the wing carries no lift. Uplines, downlines and knife edge then need no elevator of their own; level flight needs a little up upright and the same down inverted. The pages measure from that **zero-lift trim**.

The aircraft needs the same receiver output on each line whichever way you trim it, so the curves on the charts do not move: only the line they are measured from. A level trim is right at one speed only, as the lift the elevator holds changes with the square of the speed; the zero-lift trim is right at any speed. The pages have a switch to look at the other style without changing the aircraft. On a flight's Setup card, FCScore also says when your elevator rests nearer the other style's trim when you let go of the stick.

## Recent flights against the usual
Each recent flight's difference from the usual for every check, as a multiple of how much flights usually vary. Green is within the usual spread, grey up to twice it, amber beyond twice: worth a look. Hover a cell for the flight's value.

## Setup changes found
Points where the aircraft's numbers stepped and stayed. If you know what changed then (a new propeller, a moved battery), it confirms the reading; if you do not, it may be worth a look. The usual is built from the flights since the last change.

Only flights with an ArduPilot log that records the receiver inputs (RCIN) have a setup. AcroWRX flights have none.
