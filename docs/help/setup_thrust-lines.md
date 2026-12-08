# Aircraft setup: Thrust Lines

How much control the aircraft needs when you change power, from its usual flights. Near zero, the thrust line is right: the aircraft holds its line when you change power.

## The tiles
In % of the stick's half throw for each g of thrust (1% is 5 µs of receiver output).
- **Elevator with power**: positive, power pulls the nose down, so take out some downthrust; negative, power lifts the nose, so add downthrust.
- **Rudder with power**: positive, power yaws the nose left, so add right thrust; negative, take some right thrust out.
- **Aileron with power** (propeller torque): a large value means power rolls the aircraft: check the wing incidences, or use a throttle-to-aileron mix.

Each tile shows the usual, how much flights vary, and the latest flight's difference from the usual. The charts below show each flight, as on Control Effectiveness.

## Control against throttle
What the aircraft needed of the elevator and the rudder at each throttle position on steady straight lines: what a throttle-to-elevator or throttle-to-rudder mix would have to give, if you mix rather than move the thrust line. A flat line needs no mix. Both axes are the receiver's output in µs; the dotted lines are the neutrals.

To check a mix, open the radio's servo monitor, hold the throttle at a point's position and read the other channel: it should show the point's number. The % here assume 1500 µs is 0% and ±500 µs is ±100%, so compare in µs where your radio allows.
