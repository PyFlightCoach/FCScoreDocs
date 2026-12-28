---
status: coming-soon
---

# Aircraft setup: Planes

The Aircraft setup pages, and the setup on a flight's results, are for subscribers, and subscriptions are not on sale yet. Your aircraft, your flight labels and your setup notes stay. {coming-soon}

From the stick inputs in your logs, FCScore works out what your aircraft needs: where its CG is, how its thrust line behaves, what your knife-edge mixes should be and how its wing lifts. Over several flights of the same aircraft its **usual** setup builds up, setup changes show, and each new flight is compared with the usual.

The setup has seven pages, in the menu at the top of the site: **Planes** (this one), **Trim**, **KE Mixing**, **Thrust Line**, **Aerodynamics**, **Linkages** and **Rates**. The other six show the aircraft chosen in the bar at their top. Each page's help (the **?** at the top of the site) says what its numbers and charts mean.

## Getting started
1. **Add an aircraft** with a name you will recognise, and choose its **Trimming method** (see **Trim styles** below). Give its **flying mass** (kg) and **wing area** (dm²) if you know them: they only set the scale of the lift and side-force plots under Aerodynamics.
2. **Label your flights** with the aircraft they were flown with. **Show the flights** lists those without one; where FCScore can tell (the same receiver channels and a similar fit to one of your labelled aircraft) it suggests one, and **Use every suggestion** accepts them all. A suggestion is not saved until you use it. A suggestion with a warning sign matches the channels but not the fit: check it.
3. **Calculate the setups.** New uploads get their setup calculated as they are uploaded. Older flights need it once, and again when FCScore changes how it is calculated: **Calculate setup for n flights** downloads each flight's log in turn (several MB each, a few seconds a flight) and saves its setup with the flight. Keep the Setup pages open until it finishes; the other Setup pages can be visited meanwhile.

## Your aircraft
Each aircraft's card shows its flights, how many have a setup, and its wing loading when the mass and area are given. Click a card to choose the aircraft the other pages show. The pen on a card opens the aircraft's settings, with its **Radio file**: your radio's model file, for the flight modes, rates and mixes (see the help of **Rates**).

## Trim styles
Pilots trim the elevator one of two ways. The **Trimming method** on each aircraft's card sets which one the Trim, KE Mixing and Thrust Line pages measure from:

- **Conventional** (most pilots): the elevator is trimmed for hands-off upright level flight. Down thrust then keeps the uplines straight, down elevator at low throttle (a throttle-to-elevator mix) keeps the downlines straight, and down elevator with rudder (a rudder-to-elevator mix) takes the level flight's up trim out in knife edge. The pages measure from the **level trim** at your **trim speed**: the airspeed of your usual level lines, or one you type on the card.
- **Gravity neutral**: the elevator is trimmed on a vertical downline, where the wing carries no lift. Uplines, downlines and knife edge then need no elevator of their own; level flight needs a little up upright and the same down inverted. The pages measure from that **zero-lift trim**.

The aircraft needs the same receiver output on each line whichever way you trim it, so the curves on the charts do not move: only the line they are measured from. A level trim is right at one speed only, as the lift the elevator holds changes with the square of the speed; the zero-lift trim is right at any speed. The pages always measure from the aircraft's own style, and say which at their top: to change it, change the aircraft's card here. On a flight's Setup card, FCScore also says when your elevator rests nearer the other style's trim when you let go of the stick.

## Recent flights against the usual
Each recent flight's difference from the usual for every check, as a multiple of how much flights usually vary (+ above the usual, − below). Green is within the usual spread, grey up to twice it, amber beyond twice: worth a look. Hover a cell for the flight's value. The usual is this aircraft's flights since the last setup change.

## Setup changes
Points where the aircraft's numbers stepped and stayed, and the changes you noted. A change found near a note is taken to be that change; one found with no note is a question: if you know what changed then (a new propeller, a moved battery), note it. The usual is built from the flights since the last change.

## Setup notes
What you changed on the aircraft, put on the flight it was first flown with. **From this flight on** starts the usual again at that flight; **this flight only** leaves the flight out of the usual (a heavy pack for one flight, say). Notes show on the charts over time.

## Setup options
Things you swap between flights without changing the setup: battery packs of different weights, say. Give the aircraft an option (Battery) with its choices (one per pack), then pick the choice on each flight: on the Setup card, in the recent flights table, or when you upload. A flight takes the choice of the flight before until you change it.

The usual then fits an offset for each choice against the one flown most, so a flight is compared with the aircraft on its own pack, swapping packs is not taken for a setup change, and the table shows what each pack does to the checks (± one standard deviation; bold when the offset is more than twice that). It firms up as each choice is flown more.

Only flights with an ArduPilot log that records the receiver inputs (RCIN) have a setup. ArduPilot's black box firmware turns the receiver input off when it arms the board, so those flights have none until the black box is switched off; see [Logging your RC input](../instructions/scoring/logger_setup.md#rcin). AcroWRX flights have none.
