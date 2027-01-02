# Intra Element Assessment

Downgrades that depend on how the elements themselves are flown, and not on a comparison between them, are called *intra* element downgrades. Examples are the roundness of a loop, the heading drift along a line or the amount of rotation in a roll. Each one is listed, with its description and rulebook references, in the [downgrade reference](../downgrades/index.md).

Which downgrades apply to an element depends on the rules of the discipline (F3A, IMAC, IAC etc.), the type of element (line, loop, snap, spin, stall turn, roll), and the elements before and after it. For example, in F3A the usual heading and pitch drift checks do not apply to the lines before and after a spin or a stall turn. The aircraft is slowing down or speeding up there, and has to be judged by its attitude for part of the line, so those lines have checks of their own. If a downgrade looks wrong, is missing, or is too harsh or too kind, let us know.

An intra element downgrade does not always stop at the end of an element. Neighbouring elements that should be flown as one are joined and judged together. The drift of a line with a roll in it is charged as if it were one line, so an error that is already there is not charged again after a split. The roundness of a loop is judged over all its parts that share the same centre, and speed in F3A is judged over a run of lines and loops. Where elements are joined for a downgrade, the word *element* below means the whole of that run.

Every intra element downgrade is calculated in the same way. The steps below follow the order in which the analysis performs them.

## 1. Measure

A measurement is taken of the flown data, sometimes with reference to the template of the correct manoeuvre. The result is a value at every time sample. Examples are the angle between the flown track and the template track on a line, or the radius of the loop at each instant.

For example Line Heading Drift ([F3A](../downgrades/f3a.md#track_z), [IMAC](../downgrades/IMAC.md#track_z)) measures the sideways angle between the flight path and the template line. On a vertical line IAC and CIVA judge the attitude instead, with [Vertical/45° Line Yaw](../downgrades/IAC.md#yaw). [Loop Roundness](../downgrades/f3a.md#radius) (`radius`) measures the radius of a circle fitted to the loop, and how much the aircraft's distance from its centre varies.

## 2. Estimate the visibility

Each measurement has one or more visibility models. They estimate, at every sample, how easy the error is to see from the judge's position, as a weighting between zero (hard to see) and one (easy to see). The weightings are multiplied together if there are several. They consider the direction of the error compared with the line of sight, whether the aircraft is seen side-on or from its top or underside, how high or wide it is in the box, how easy the line or bank angle is to picture, and how much of a loop or roll was flown. Many downgrades also have a fixed balancing factor. The models are described on the [visibility page](visibility.md).

## 3. Apply the visibility to the measurement

The measurement is reduced according to the visibility weighting. Small errors are reduced most, and the reduction fades as the error grows. Errors at or beyond the limit of the downgrade curve (see step 6), 90 degrees for track and roll, are counted in full. See [visibility](visibility.md) for the function.

There is no separate smoothing step in the scoring of a downgrade. The measurement is used at the sample rate of the flight data. Criteria that look for increases in an error (such as track and roll) treat each separate rise as an error, and criteria such as loop roundness use the variation of the whole element.

## 4. Select the region

Some downgrades only apply to part of the element. A selector picks the samples to use. Examples are a single point (the last sample of a loop, or the point one second before an F3A manoeuvre starts), the two seconds before the first manoeuvre and after the last one in IMAC, IAC and CIVA, or the section of a spin in which the aircraft is autorotating. Where there is no selector the whole element is used. The selector is applied to the measurement and its visibility, not to the raw flight data, so the measurement is made over the whole element and the selected samples are then scored.

## 5. Find the downgradable points

The criteria identify what is charged in the selected samples. Depending on the downgrade this is:

- every increase in the error away from zero, from each trough to the following peak (track and roll errors). A decrease is free, so correcting an error costs nothing but a drift that builds up does.
- one value for the whole selection, such as the variation of the radius around its average (loop roundness),
- the single largest value above or below a limit,
- the whole error at one point (the roll angle at the end of a roll, the track at the end of a loop),
- how far a duration falls short of a minimum or goes past a maximum (pauses, the lines either side of a roll, a snap or spin that is slow to start),
- each stretch outside a boundary (positioning).

## 6. Look up the downgrade

Each error is converted to a downgrade by an error to downgrade curve defined for that downgrade in the discipline's rules. In the rules data a curve is given as an exponent, a reference error and the downgrade at that error. For example the track and roll curves are linear, and at 90 degrees they give 6 points in F3A, 10 in IMAC and 20 in IAC and CIVA. The downgrade is the sum over all the points found in step 5.

## The lines between manoeuvres

The line between two manoeuvres is split at its middle, and each half is analysed with the manoeuvre next to it. How it is judged depends on the rules:

- **F3A.** The last second of the line before a manoeuvre and the first second of the line after it are judged. On the way in, the whole track and roll error one second before the start is charged, and then any growth in the error up to the start. On the way out only growth is charged, because an error already there at the end of the manoeuvre was charged inside it. If the line is short the window stops at its middle, so the same piece of line is never charged twice. Lines next to spins and stall turns have their own track checks.
- **IMAC, IAC and CIVA, power and glider.** The line before a manoeuvre belongs to that manoeuvre. Drift and roll errors that build up on the line after a manoeuvre are added to the next manoeuvre's score. The line before the first manoeuvre and the line after the last one have no neighbour, so two seconds of each are judged.

## Manoeuvre size

Criteria that charge every separate increase, such as track and roll deviations, would charge a larger manoeuvre more simply because it takes longer to fly. In the F3A and IMAC rules, the downgrades of this kind that look at a whole element are therefore multiplied by (reference duration / flown duration) to the power 0.75, and the factor is limited to between 0.7 and 1.4. They include the track and roll drift of lines and the drift out of the plane of a loop. The IAC and CIVA rules have no such factor. The durations are those of the elements between the entry and exit lines. Downgrades that look at only part of an element (such as the last second of a line) are not scaled. The details of each downgrade in the [downgrade reference](../downgrades/f3a.md#track_z) say whether it is scaled.

## From downgrades to the score

The downgrades from every element are added up, as are the inter element and positioning downgrades. The manoeuvre score is 10 minus the intra, inter and positioning totals, and it cannot go below zero. For IMAC, IAC and CIVA the positioning downgrades normally go into one mark for the whole sequence instead (see [positioning](box.md#where-the-box-downgrades-go)).

Before they are added, each individual downgrade is passed through the difficulty setting. At difficulty 3, the default, the downgrade is unchanged. Difficulties 1 and 2 reduce downgrades below 6 points: a 1 point downgrade becomes about 0.7 at difficulty 1 and about 0.84 at difficulty 2, and a 6 point downgrade stays at 6.

The downgrades can optionally be truncated, which means rounded down to a multiple of half a point, as is done on judges' scores. The intra downgrades are added up first and the total is rounded down. Each inter element and positioning downgrade is rounded down by itself before it is added. The sequence mark for positioning in IMAC, IAC and CIVA is never rounded. The analysis server calculates both the truncated and untruncated scores, and the client displays the one selected. The analysis tools that compare scores use the untruncated version.

When a whole schedule is scored, the manoeuvre scores are weighted by the K factor of each manoeuvre in the schedule.
