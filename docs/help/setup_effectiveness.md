---
status: coming-soon
---

# Aircraft setup: Control Effectiveness

How much stick the aircraft needs for what it does, scaled to 30 m/s so that flights at different speeds compare. Numbers are in % of the stick's half throw per g (1% is 5 µs of receiver output). A stick with two servos shows a value for each, labelled with its receiver channel.

- **Elevator per g (CG)**: up elevator for each g of pull. There is no right value: higher means the CG is further forward (steadier, heavier in pitch), lower further back. A change of more than about 0.5 from your usual means the CG or the elevator throw has moved.
- **Rudder per g of side force**: rudder for each g of side force in knife edge. Lower holds knife edge more easily. A change means the side area, the rudder or its throw changed.

Both change when a throw, a servo or a surface changes, so a step that stays is worth a look.

## Pull and push
The elevator's need is fitted with a term that grows with the square of the load, so a pull and a push need different amounts: the chart draws each setup period's usual twice, **pull** (solid) and **push** (dotted), for 1 g each way, and gives both numbers under it. Each flight's point is its value with no load, between the two. The rudder is fitted with one term for both sides: its effectiveness is the same left and right in the model, and a difference between the sides shows as the rudder's trim instead.

## Over time
Each check flight by flight, on an axis from zero so a change reads against the size of the value. Each point is a flight, its bar how uncertain it is, and the line across a setup period is its usual. A step that stays is a setup change (dashed yellow: found; teal: noted, with ✎ to hover; dotted teal: noted but not seen in the numbers); a grey × is a flight noted as a one-off. Colour is the setup period, marker shape the schedule; for a stick with two servos, filled is the first servo and open the second. Single flights away from the rest are usually gusty days or poor logs. Hover over a point (or tap it) for its numbers.
