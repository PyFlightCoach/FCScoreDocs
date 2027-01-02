# Visibility

A judge sees the manoeuvre from one position, and some errors are easy to see from there and others are not. A track error along the line of sight is almost invisible, a roll error is hard to see when looking at the underside of the aircraft, and small errors in a distant, high manoeuvre are harder to see than the same errors close and low. FCScore models this by weighting errors by how visible they are.

Imagine 100 very competent, honest judges. They all know the rules very well, but they are human, so they will not all notice every error. FCScore attempts to reproduce the average of that group. A hard to see error worth 1 point that 10% of them would notice gets a downgrade of 0.1 points. An easy to see one that 90% of them would notice gets 0.9 points. An error large enough for every judge to notice is counted in full.

## The visibility weighting

For each measurement the visibility is a weighting between 0 (cannot be seen) and 1 (fully visible), calculated at each sample of the flight. Each downgrade specifies which visibility models apply to it, and if there are several they are multiplied together.

To notice an error, a judge has to do two things: picture what the correct manoeuvre looks like, and see how the aircraft differs from it. The models fall into the same two groups.

### Picturing the correct manoeuvre

Nothing in the sky shows the judge where the line should go or where the roll should stop, so they have to imagine it. How easy that is depends on the manoeuvre, not on how it was flown or where.

- **Angle of the line.** Horizontal and vertical lines are the easiest to picture. 45 degree lines, such as the one in a half Cuban eight, are harder, and the angles in between are the hardest.
- **Bank angle.** In the same way wings level, knife edge and inverted are the easiest bank angles to picture. For a roll it is the angle that the roll should have reached that counts, not the angle that it did reach.

### Seeing the error

These models say how much of the difference shows from the judge's position. They are computed from the position of the aircraft relative to the judge (the view vector), its attitude, and the direction of the error.

- **Direction of the error.** A vector error (such as track) is easiest to see when it is perpendicular to the view vector, and hardest when along it. On a vertical up-line in front of the judge, for example, leaning to one side is easy to see, and leaning towards or away from the judge is hard. The weighting falls from 1 to 0.2 as the angle changes from perpendicular to parallel.
- **Attitude.** Roll and pitch angle errors are easiest to see when the body of the aircraft is edge on to the judge and hardest when the judge is looking at the top or bottom of it. As the aircraft rolls, the wing tips move up and down, and that is the biggest movement there is to see. Edge on, the judge sees all of it. Looking at the top or bottom, most of it is towards or away from the judge. Roll and pitch rates and the nose drop of a spin use similar models.
- **Loop shape.** Errors in the shape of a loop are most visible when the view vector is along the loop axis (the loop is seen face on), and least when it is seen edge on. For the rate of turn, the radial direction of the loop is used.
- **Position in the box.** The weighting falls for an aircraft that is high or wide in the box, away from straight in front of the judge. In every rule set this applies to nearly all the intra downgrades, on top of the others.
- **Part elements.** Some downgrades are scaled by the amount of loop or roll flown, so the quarter loop into a hammerhead is weighted at about a quarter of a full loop.

### An example

An aircraft rolls to inverted on a 45 degree up-line in an IMAC sequence, high and to one side, and stops short of inverted. The 45 degree line makes the correct attitude harder to picture. From there the judge also sees more of the top or bottom of the aircraft than of its side, so the error is harder to see. The same error after a roll on a horizontal line, low and in front of the judge, is easy on both counts and costs more.

### Fixed factors

Some downgrades also have a fixed balancing factor, which is the same wherever the aircraft is. It belongs to neither group. Their details in the downgrade reference say so.

Positioning downgrades have their own models:

- **F3A top, left and right.** The error is easier to see when the aircraft is low and harder when it is high.
- **F3A back, and every wall of the rectangular boxes.** It depends on the direction of the error. A distance along the line of sight is hardest to see, so being too far out is hard to judge straight ahead and easier to judge off to one side.
- **Centring.** It is harder to judge when the aircraft is high or wide in the box.

Inter element comparisons are weighted by the size of the elements compared with the height of the box (see [inter element assessment](inter.md)).

## How it is applied

Visibility reduces every error that is smaller than a limit, the small ones most. A visibility weighting `v` reduces an error `x`, expressed as a fraction of the limit of the downgrade curve (the error at which the downgrade reaches the largest value in the rules data, for example 90 degrees for the F3A track downgrade), as follows:

- if the error is greater than the limit it is unchanged,
- otherwise it becomes (1 - v) x^3 + v x, in units of the limit.

With v = 1 the error is unchanged. With a lower v a small error is reduced to about v times its size, because the cubic term is tiny for small x, and the reduction fades smoothly to nothing as the error approaches the limit. With v = 0.5, for example, an error of a sixth of the limit counts for about half, one of half the limit for five eighths, and one at the limit in full. The limit is 90 degrees for a track, attitude or roll angle error. A downgrade's fixed balancing factor is part of v, so it fades out in the same way. The inter element weighting is different: it scales the downgrade of each comparison directly.

The same function is used for all intra and box downgrades. For the downgrades that measure variation, such as loop roundness, it is applied to the deviations from the average, and for the box downgrades it is applied to the distance outside each wall.

Each downgrade's visibility is described in the [downgrade reference](../downgrades/index.md).
