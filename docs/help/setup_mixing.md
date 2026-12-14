---
status: coming-soon
---

# Aircraft setup: Knife-Edge Mixing

What the aircraft needs of the elevator and the ailerons as you move the rudder in knife edge, from its usual flights together. These are the outputs the receiver should give, so they tell you what your rudder-to-elevator and rudder-to-aileron mixes should be. The throttle mixes are under **Thrust Lines**. Choose **Usual** or one of its flights above the charts.

## Reading the charts
- Both axes are the receiver's output in µs, as a servo monitor shows them. Hover over the chart (or tap it) for the numbers at that rudder position.
- The solid line is the fit for the usual: the model the aircraft's flights were fitted with, over the whole rudder range. The shading round it is the **95% band of the fit**, how far the fit could be out from what the flights tell it; it widens away from the rudder positions flown. The line is lighter beyond the rudder you flew in knife edge, where it is an extrapolation.
- The open circles are what the aircraft needed on steady knife-edge lines (the middle value at each step of the rudder, with the middle half of the samples as a bar): the measurements the fit should follow.
- With a flight chosen, its own fit is the dashed line and its measurements the circles.
- The dotted lines are the neutrals: each control's output at its trim, where the curve crosses.
- A flat line needs no mix. A slope is the mix: the output the other channel should give at each position.

## Reading values off
Click the chart to list the outputs at that rudder position in a table under it, sorted by the rudder: each servo's output and how far it is from the trim the page measures from. Click more places to build up the points of a radio's curve mix; remove a row with its ×.

## For a conventional trim: the roll mix
With a conventional trim the elevator holds the up trim level flight needs, so knife edge needs that much down elevator. The dashed green line across the elevator chart is the **level trim**, and the dash-dot green curve is a **roll mix**: the rudder-to-elevator curve that lets you hold no elevator through a roll from upright to knife edge. In a roll the wing needs less lift as the bank grows and the rudder holds more, so the curve stays flat round the centre, where the up trim is still needed, and drops steeply near the knife-edge rudder, where it reaches what knife edge needs. Beyond the knife-edge rudder (a slower knife edge) it stays there.

The **airspeed** slider sets the speed of the knife edge: slower needs more rudder, faster less, and the roll mix moves with it, while the level trim stays at your trim speed. It opens at the speed of your usual knife edges. The dots on the curve are the points for a radio's curve mix: the rudder at 0, 50, 75, 90 and 100% of the knife-edge rudder; hover for each.

The curve is a guide worked out from the aircraft's lift and knife-edge rudder, not fitted to your rolls: checked against the steady parts of one pilot's 4- and 8-point rolls it was within about half the level up trim, closest near knife edge. Fine-tune the mix in the air. The inverted half of a roll cannot be mixed this way, as the rudder goes back to centre while the elevator needs more push: it stays a push on the stick.

## Checking a mix on your radio
The log holds what the receiver sent, not your transmitter's mix settings. To check a mix, open the radio's servo monitor, hold the master stick at a point's position on the chart and read the other channel: it should show the point's number. Radios show % on different scales: the % here assume 1500 µs is 0% and ±500 µs is ±100%, so compare in µs where your radio allows.
