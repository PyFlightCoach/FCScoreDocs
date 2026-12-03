# Next release (draft)

!!! warning "Not released"
    This page collects the changes waiting for the next scoring release. It changes how
    flights are scored, so the release gets a new version number (not a `.post` release),
    which replaces the title of this page when it is released.

## Sizes compared with the first

**For IAC, IAC Glider, CIVA, CIVA Glider and IMAC.**

Loop Radius Matching and Line Length Matching now compare each radius or line with the first
one in the figure, as all four rulebooks say (IAC 27.9.5 and 27.13.5, CIVA B.8.1.5, CIVA-G
B.8.1.12, IMAC 7.1 and 8.7.1 c). Until now each was compared with the previous one. F3A keeps
comparing each value with the previous one. The hover label on these downgrades reads "Change
from first".

**Stored schedules** keep the comparisons they were saved with, so their flights score as
before. A schedule read from OLAN again, or a figure built again from the rule set, compares
with the first.

**Effect on scores.** A figure that links two sizes, which is most of them, scores the same
either way. With more (the four corners of a square loop, the eight of an octagonal loop) a
size that grows a little at every corner costs more than before, while one that wanders back
and forth costs less. In the sequences checked for the
[OLAN sizing update](1.0.0.md#matching-sizes-in-figures-read-from-olan), flown with every loop
radius and line length varied by up to 30%, two figures changed: a CIVA figure gained 0.19
and an IAC figure lost 0.04. The sequences' average figure scores moved by less than 0.03.

## Spin nose drop measured until the nose has dropped

**For F3A.**

[Spin Nose Drop](../downgrades/f3a.md#drop_pitch_rate) checks that the nose drops decisively
as the model stalls into the spin. It charges time spent with the nose dropping slower than
10° per second. Until now it looked at the spin from its start to the first 15° of rotation.
It now stops at 15° of rotation or when the nose has dropped 7.5°, whichever comes first.

In a clean stall break the nose drops first and then, for a moment as the wing drops, the
nose-down rate pauses. The old window took in that pause and charged it whenever the spin
was taken to start at the stall break, so the split was pushed later and the nose drop
was charged instead as a descent before the spin. A model that rotates without the nose
dropping is still checked over the whole 15° of rotation.

**Effect on scores.** Only F3A spins change, and only where the nose drops before the wing.
In a P27 spin flown that way, the spin scored 8.86 instead of 8.47 with the split at the
stall break. A spin entered with a climb and a late nose drop scored the same as before.
Stored schedules keep the definitions they were saved with until they are built again,
which the release does.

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

## Snaps must break in the required direction

**For IMAC, IAC, IAC Glider, CIVA and CIVA Glider.**

[Positive Snap Pitch Break](../downgrades/IMAC.md#pos_break_pr) and
[Negative Snap Pitch Break](../downgrades/IMAC.md#neg_break_pr) check that a snap starts with a
clear pitch break, at least 30° per second in the first 15° of rotation. Until now they took the
size of the pitch rate whichever way the nose moved, so a snap broken the wrong way passed. They
now look only at the required direction: nose up (toward the canopy) for a positive snap, nose
down (toward the wheels) for a negative one, as the rules say (IMAC 8.9.3 b, IAC 28.22.2). A
break the wrong way is charged at least as much as no break at all. CIVA rules make it a hard
zero; FCScore charges it as a missing break instead. F3A is unchanged.

**Negative snaps in stored schedules.** Until the 1.0.0.post release that fixed it, a negative
snap read from OLAN (`if`) was built as a positive one, so a correctly flown negative snap
would now be charged as a wrong-way positive one. Stored schedules with negative snaps,
including the IMAC 2026 knowns, are corrected before this release.

**Effect on scores.** A snap broken in the required direction scores as before. A snap broken
the wrong way loses about a figure's worth: in one recorded IMAC Advanced negative snap flown
where a positive one was called, this downgrade went from 0.07 to 12.1. Not yet measured across
stored flights.
