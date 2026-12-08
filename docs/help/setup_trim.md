# Aircraft setup: Control Trim

## Neutrals
Each stick's **neutral** is the receiver output (µs) where the control sits when the aircraft flies straight with no load and no power effect: the trim the fit found, the median over the usual flights. Check it on your radio's servo monitor. The **trim** below it is the same as a stick command, in % of the stick's half throw, from where you hold the stick most of the flight. **Throttle range** is the idle and full throttle output seen in flight.

## Trim with power (the thrust line)
How much control the aircraft needs when you add power, in % of half throw per g of thrust. Near zero is best: the aircraft holds its line when you change power.
- **Elevator with power**: positive, power pulls the nose down, so take out some downthrust; negative, power lifts the nose, so add downthrust.
- **Rudder with power**: positive, power yaws the nose left, so add right thrust; negative, take some right thrust out.
- **Aileron with power** (propeller torque): a large value means power rolls the aircraft: check the wing incidences, or use a throttle-to-aileron mix.

The charts below the tiles show each flight, as on Control Effectiveness.

## Sticks with two servos
When a stick drives two servos (an aileron servo in each wing), each servo's neutral is listed with the **trim split** (how far the two sit apart at the trim), **first moves more** (+10% is the first moving 10% more than the second, both ways) and the **differential** (how much more one moves one way than the other). Moments when the two leave their usual link, mostly a spin mode raising both ailerons and snaps, are left out of every number.
