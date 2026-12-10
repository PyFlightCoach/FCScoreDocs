# Aircraft setup: Thrust Lines

How much control the aircraft needs when you change power, from its usual flights. Near zero, the thrust line is right: the aircraft holds its line when you change power.

## Prop wash on the tail
The propeller's slipstream raises the air speed over the tail, so with power on the elevator does more and the aircraft needs less of it. FCScore divides every elevator term by 1 + c × (thrust − drag) / (dynamic pressure) and finds one **c** for each aircraft, the one that fits its flights best. It is why the elevator a line needs changes less at low speed than a straight-line fit would say.

## The tiles
In % of the stick's half throw for each g of thrust (1% is 5 µs of receiver output).
- **Elevator with power**: positive, power pulls the nose down, so take out some downthrust; negative, power lifts the nose, so add downthrust.
- **Rudder with power**: positive, power yaws the nose left, so add right thrust; negative, take some right thrust out.
- **Aileron with power** (propeller torque): a large value means power rolls the aircraft: check the wing incidences, or use a throttle-to-aileron mix.

Each tile shows the usual, how much flights vary, and the latest flight's difference from the usual. The charts below show each flight, as on Control Effectiveness.

## Control against throttle
What the aircraft needed of the elevator and the rudder at each throttle position on steady straight lines: what a throttle-to-elevator or throttle-to-rudder mix would have to give, if you mix rather than move the thrust line. A flat line needs no mix. Both axes are the receiver's output in µs; the dotted lines are the neutrals.

The open purple diamonds are where the stick rested when you let go of it at each throttle: your trim with the mix your radio gives at that throttle, as set. Where they follow the curve, your mix gives what the aircraft needs.

With a conventional trim a dashed green line marks the **level trim**, and the notes under the elevator chart say what the uplines at full power and the downlines at idle need from it: the first is for down thrust (or a throttle-to-elevator mix at full throttle), the second for a throttle-to-elevator mix at idle. On the **Elevator with power** tile, a conventional trim wants the thrust line to take out the level up trim on a full-power upline, not to read zero.

To check a mix, open the radio's servo monitor, hold the throttle at a point's position and read the other channel: it should show the point's number. The % here assume 1500 µs is 0% and ±500 µs is ±100%, so compare in µs where your radio allows.
