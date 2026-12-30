# Positioning Assessment

Positioning downgrades are charged when a manoeuvre is not centred, or leaves the box in which it is supposed to be flown. They depend on the shape of the box, which is part of the rules of each discipline, and on the position of the judge.

## Box shape

- **F3A** uses a triangular box. The pilot stands at the origin and the box is defined by angles from the pilot: a width of 120 degrees (60 degrees either side of the centre), a height of 60 degrees and a floor of 15 degrees. Distance limits (150 m to 175 m in the rules data) are measured in metres. Limits are therefore measured as an angle, so the allowance grows with distance.
- **IMAC, IAC, IAC Glider, CIVA and CIVA Glider** use a rectangular box, with limits in metres for width, depth, floor and height. In IAC and CIVA the floor and ceiling depend on the category. The IMAC rules do not define a box, so FCScore uses its own estimate, which [depends on the class](../releases/1.0.0.md#imac-boxes-by-class).

The box that applies to a flight is the one chosen in the [box definition](../instructions/scoring/box_definition.md) and the schedule.

## Box downgrades

For each wall of the box, the measurement is how far the aircraft is outside it. Each stretch outside the box is charged by the average distance beyond the wall, weighted by the share of the manoeuvre's duration it lasts for, so a small or short excursion costs little. In each discipline some or all of these are defined. The F3A downgrades are:

- [Top](../downgrades/f3a.md#top): angle above the height limit.
- [Left](../downgrades/f3a.md#left) and [right](../downgrades/f3a.md#right): beyond the 60 degree lines.
- [Back](../downgrades/f3a.md#back): distance beyond the back limit, with backward drift of a spin during the manoeuvre allowed for. In F3A there is no front or bottom downgrade.

The rectangular boxes also have front and bottom walls. The keys are `top`, `right`, `left`, `back`, `front` and `btm` on [IMAC](../downgrades/IMAC.md#top), [IAC](../downgrades/IAC.md#top), [IAC Glider](../downgrades/IACGlider.md#top), [CIVA](../downgrades/CIVA.md#top) and [CIVA Glider](../downgrades/CIVAGlider.md#top).

Visibility reduces small errors in the same way as intra downgrades (see [visibility](visibility.md)). Errors are charged in full from 15 degrees beyond the F3A top, left and right limits, 90 m beyond the F3A back limit, 300 m beyond an IMAC wall and 400 m beyond an IAC or CIVA wall. Which visibility applies depends on the rules and the wall: the F3A top, left and right limits are easier to judge when the aircraft is low, and the others depend on the direction the aircraft is seen from.

## Where the box downgrades go

In F3A each manoeuvre's box downgrades are taken off that manoeuvre's score.

IAC, IAC Glider, CIVA, CIVA Glider and IMAC judges instead give the whole sequence one extra mark for placing the manoeuvres in the box: Presentation (IAC), Positioning (CIVA) or Airspace Control (IMAC). It is marked from 10 to 0 and weighted by its own K factor, as if it were an extra manoeuvre. For these rulesets FCScore does not take the box downgrades off the manoeuvres. It adds up the box downgrades of all the manoeuvres of the sequence, takes the total off 10 (the lowest mark is 0) and weights the result with the schedule's K factor for the mark. A missing or failed manoeuvre adds nothing. The mark is not rounded to the steps the judges use. The manoeuvre pages still show the box downgrades, labelled as counted in the sequence score. A schedule with no K factor for the mark, such as a Freestyle programme, keeps the box downgrades on the manoeuvres. The [downgrade reference](../downgrades/index.md) describes the mark for each ruleset.

The mark covers only the positioning part of what a judge considers: for IAC Presentation the judge also considers wind management and pacing, which FCScore does not measure.

## Centring

Where a manoeuvre is a centre manoeuvre, [Centre Position](../downgrades/f3a.md#centre) charges the angle, seen from the pilot, between the centre line and the aircraft at the centre point of the manoeuvre. The absolute angle is used, so left or right is the same. Manoeuvres with no centre point are not charged. The sequence definition says where the centre is: either a boundary between two elements, or a fraction of a centred element.

For a boundary the sample at the start of the element is used. For a centred element the centre is found geometrically wherever the element rotates, because the roll rate and rate of turn of a flown element are rarely constant:

- on a roll on a line or a snap, the centre is where the flown roll angle reaches the roll angle the template has at that fraction of the element (for example, inverted half way through a full roll),
- on a loop the centre is where the flown track angle reaches the template value (for example horizontal flight at the top of a half loop from vertical up to vertical down),
- a rolling loop has two centres, one for the loop and one for the roll, and each is charged,
- other centred elements use the same fraction of the path length flown.

The centre position is a fractional sample, so the downgrade changes smoothly if the splits move.
