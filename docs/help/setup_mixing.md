# Aircraft setup: Knife-Edge Mixing

What the aircraft needed of the elevator and the ailerons as you moved the rudder on steady knife-edge lines, from its usual flights together. These are the outputs the receiver should give, so they tell you what your rudder-to-elevator and rudder-to-aileron mixes should be. The throttle mixes are under **Thrust Lines**.

## Reading the charts
- Both axes are the receiver's output in µs, as a servo monitor shows them. Hover over a point (or tap it) for its numbers.
- The line and dots are the middle value at each step, with the middle half of the samples shaded.
- The dotted lines are the neutrals: each control's output at its trim, where the curve crosses.
- A flat line needs no mix. A slope is the mix: the output the other channel should give at each position.

## For a conventional trim: the roll mix
With a conventional trim the elevator holds the up trim level flight needs, so knife edge needs that much down elevator. The dashed green line across the elevator chart is the **level trim**, and the dash-dot green curve is a **roll mix**: the rudder-to-elevator curve that lets you hold no elevator through a roll from upright to knife edge. In a roll the wing needs less lift as the bank grows and the rudder holds more, so the curve stays flat round the centre, where the up trim is still needed, and drops steeply near the knife-edge rudder, where it reaches what knife edge needs. Beyond the knife-edge rudder (a slower knife edge) it stays there.

The dots on the curve are the points for a radio's curve mix: the rudder at 0, 50, 75, 90 and 100% of your usual knife-edge rudder; the notes under the chart give the numbers each way. The curve is a guide worked out from the aircraft's lift and knife-edge rudder, not fitted to your rolls: checked against the steady parts of one pilot's 4- and 8-point rolls it was within about half the level up trim, closest near knife edge. Fine-tune the mix in the air. It is worked out for the speed of your usual knife edge: at other speeds the knife edge needs a little more or less rudder for the same elevator. The inverted half of a roll cannot be mixed this way, as the rudder goes back to centre while the elevator needs more push: it stays a push on the stick.

## Checking a mix on your radio
The log holds what the receiver sent, not your transmitter's mix settings. To check a mix, open the radio's servo monitor, hold the master stick at a point's position on the chart and read the other channel: it should show the point's number. Radios show % on different scales: the % here assume 1500 µs is 0% and ±500 µs is ±100%, so compare in µs where your radio allows.
