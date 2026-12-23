# Next release (draft)

!!! warning "Not released"
    This page collects the changes waiting for the next scoring release. It changes how
    flights are scored, so the release gets a new version number (not a `.post` release),
    which replaces the title of this page when it is released.

## Line track errors are easier to see around a pitch or yaw correction

**For F3A.** The size of this change is still being tuned; the numbers below are for the
current setting.

A judge's eye is drawn by a short pitch or yaw movement of the aircraft on a line, such as a
correction. A correction shows up the error it corrects, and the movement can start a new
error. The line track downgrades ([Line Pitch Drift](../downgrades/f3a.md#track_y),
[Line Heading Drift](../downgrades/f3a.md#track_z), the entry line and the spin approach checks)
now count an error for more in the half second before and the second after such a movement,
and for less where the aircraft is steady. F3A still judges the flight path only: a movement
with no track error costs nothing, and a steady crab into wind has no movement.

The movement is measured from the flown data alone, so it does not depend on where the
elements are split. Only rotation about the judge's line of sight counts, because that swings
the aircraft across the judge's picture. Rolling about the flight path is left out, as are the
steady rotation of a loop and the smooth change into and out of it.

**Effect on scores.** Averaged over 228 F3A flights the line track downgrades are unchanged.
Flights with smooth lines gain and flights with many visible corrections lose, by about
4 points per flight either way (robust standard deviation). The smoothest fifth of flights gain
about 2.4 points on average and the busiest fifth lose about 5. Higher-ranked pilots tend to
gain. Corrections forced by gusts count like any other, so windier flights lose about a point
on average. Of two P27 flights, the smoother one gained 4.8 points and the other 0.8.
Stored schedules keep the definitions they were saved with until they are built again,
which the release does.

## Results page: downgrades by type, and one table of them all

The manoeuvre results open on [Downgrade types](../instructions/manoeuvre_analysis/types.md), which group the
downgrades by the fault they describe. The intra, inter and Box buttons are replaced by
[All downgrades](../instructions/manoeuvre_analysis/index.md#all-downgrades), one table of every downgrade that can be
narrowed to a kind or an element. For spins and snaps, the 3D view draws the axis the aircraft turns
about and how close to it the nose may be.

**Effect on scores.** None.
