# Aircraft setup: Mixing

What the aircraft needed of one control as you moved another, from its usual flights together. These are the outputs the receiver should give, so they tell you what your mixes should be.

## Reading the charts
- Both axes are the receiver's output in µs, as a servo monitor shows them. Hover over a point (or tap it) for its numbers.
- The line and dots are the middle value at each step, with the middle half of the samples shaded.
- The dotted lines are the neutrals: each control's output at its trim, where the curve crosses.
- **Knife edge: elevator for rudder** and **aileron for rudder** are from steady knife-edge lines; **straight lines: elevator for throttle** and **rudder for throttle** from steady straight lines at each throttle position.
- A flat line needs no mix. A slope is the mix: the output the other channel should give at each position.

## Checking a mix on your radio
The log holds what the receiver sent, not your transmitter's mix settings. To check a mix, open the radio's servo monitor, hold the master stick at a point's position on the chart and read the other channel: it should show the point's number. Radios show % on different scales: the % here assume 1500 µs is 0% and ±500 µs is ±100%, so compare in µs where your radio allows.
