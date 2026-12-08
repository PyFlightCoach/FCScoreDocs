# Aircraft setup: Control Effectiveness

How much stick the aircraft needs for what it does, scaled to 30 m/s so that flights at different speeds compare. Numbers are in % of the stick's half throw per g (1% is 5 µs of receiver output). A stick with two servos shows a value for each, labelled with its receiver channel.

## The tiles
- **Elevator per g (CG)**: up elevator for each g of pull. There is no right value: higher means the CG is further forward (steadier, heavier in pitch), lower further back. A change of more than about 0.5 from your usual means the CG or the elevator throw has moved.
- **Rudder per g of side force**: rudder for each g of side force in knife edge. Lower holds knife edge more easily. A change means the side area, the rudder or its throw changed.

Each tile shows the usual, how much flights vary, and the latest flight's difference from the usual (green within the spread, amber beyond twice it).

## Over time
Each check flight by flight: each point is a flight, its bar how uncertain it is, and the line across a setup period is its usual. Colour is the setup period, marker shape the schedule; for a stick with two servos, filled is the first servo and open the second. A dashed yellow line marks each setup change found. Single flights away from the rest are usually gusty days or poor logs.
