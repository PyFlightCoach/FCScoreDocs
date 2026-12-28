---
status: coming-soon
---

# Aircraft setup: Thrust Line

How much elevator, rudder and aileron the aircraft needs when you change power, from its usual flights. Near zero, the thrust line is right: the aircraft holds its line when you change power. Choose **Usual** or one of its flights above the charts.

## Control against throttle
What the aircraft needs of the elevator, the rudder and the ailerons at each throttle position on straight lines: what a throttle-to-elevator, throttle-to-rudder or throttle-to-aileron mix would have to give, if you mix rather than move the thrust line. A flat line needs no mix.

- Both axes are the receiver's output in µs; the dotted lines are the neutrals. Hover over the chart (or tap it) for the numbers at that throttle.
- The solid line is the fit for the usual, at the **airspeed** the slider sets: the thrust each throttle gives changes with the speed (a propeller gives less at speed), and the thrust minus drag is what the aircraft's thrust terms act on. The slider opens at your trim speed for a conventional trim, else the speed of your usual straight lines. The shading is the **95% band of the fit**; the line is lighter beyond the throttle you flew on straight lines.
- The thrust at each throttle comes from the throttle estimate (see Trim's help): a rough fit to the throttle you held on steady lines of each angle and speed. Until your flights have lines at more than one angle there is no estimate, and the charts show the measurements as lines instead.
- The open circles are what the aircraft needed on steady straight lines at each throttle, at whatever speeds you flew them (the middle value, with the middle half of the samples as a bar). Only throttles you held on steady lines count: samples at a throttle you only passed through, such as a moment of a throttle cut on an aircraft flown down its downlines at part throttle, are left out, and the line is lighter there, where the propeller would be braking and the curve is an extrapolation. With a flight chosen, its own fit is the dashed line and its measurements the circles.
- The open purple diamonds are where the stick rested when you let go of it at each throttle: your trim with the mix your radio gives at that throttle, as set. Where they follow the curve, your mix gives what the aircraft needs.

Click the chart to list the outputs at that throttle in a table under it, sorted by the throttle, with each servo's distance from the trim the page measures from. Each one is marked × on the curves.

## For a conventional trim
A dashed green line marks the **level trim**, and the notes under the elevator chart say what the uplines at full power and the downlines at idle need from it, at the slider's airspeed: the first is for down thrust (or a throttle-to-elevator mix at full throttle), the second for a throttle-to-elevator mix at idle. On the **Elevator with power** tile, a conventional trim wants the thrust line to take out the level up trim on a full-power upline, not to read zero.

The curve itself does not depend on the trimming method set on the aircraft's card: the aircraft needs the same receiver output at each throttle whichever way you trim. What moves is the zero it is measured from: the neutral for gravity neutral, the level trim for conventional. The readings table's "from" column and the notes give the curve from that zero, which is what a mix adds to your trim.

## Prop wash on the tail
The propeller's slipstream raises the air speed over the tail, so with power on the elevator does more and the aircraft needs less of it. FCScore divides every elevator term by 1 + c × (thrust − drag) / (dynamic pressure) and finds one **c** for each aircraft, the one that fits its flights best. It is why the elevator a line needs changes less at low speed than a straight-line fit would say.

## The tiles
In % of the stick's half throw for each g of thrust (1% is 5 µs of receiver output).
- **Elevator with power**: positive, power pulls the nose down, so take out some downthrust; negative, power lifts the nose, so add downthrust.
- **Rudder with power**: positive, power yaws the nose left, so add right thrust; negative, take some right thrust out.
- **Aileron with power** (propeller torque): a large value means power rolls the aircraft: check the wing incidences, or use a throttle-to-aileron mix.

Each tile shows the usual, how much flights vary, and the latest flight's difference from the usual. The charts below show each flight, as on Linkages.

## Comparing with your radio
Add your radio's model file to the aircraft under **Planes** (the pen on its card); Rates' help says where to find it and which versions can be read. Each chart then has a purple line, **Your radio**: what your mixes give, drawn level with the need over the throttles you flew, because your trim sets its height. The notes under the chart say what the aircraft needs, what your radio gives and whether to leave it because the difference is too small for these flights to tell. This need is an estimate fitted to whole flights, so check it on uplines and downlines you hold before you change a mix.

The mixes are those of the flight mode you use for lines, as ticked in the table under **Rates**. Choose another above the charts to look at it for now. Choose the file again after you change a mix.

## To set on your radio
Open this under a chart for the same need in the numbers you set on a radio:

- **Without a file**: the need as a plain mix percentage, for channels that all have the same travel, and the points of a curve, 100% being 500 µs of travel.
- **With your radio's file**: the points of a curve in your radio's own numbers and signs, allowing for its output limits and centres. They are for a mix from the throttle channel with a weight of 100%, in place of the one you have.

The points go only as far as you have flown enough. They are measured from the middle of the throttle, as your trim sets the rest.

## Checking a mix on your radio
Open the radio's servo monitor, hold the throttle at a point's position and read the other channel: it should show the point's number. The % here assume 1500 µs is 0% and ±500 µs is ±100%, so compare in µs where your radio allows.
