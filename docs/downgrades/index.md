# Downgrades

This is the reference for every downgrade FCScore can apply. There is one page per ruleset:

- [F3A](f3a.md)
- [IMAC](IMAC.md)
- [IAC Power](IAC.md)
- [IAC Glider](IACGlider.md)
- [CIVA](CIVA.md)
- [CIVA Glider](CIVAGlider.md)

The pages describe scoring version **1.1**, released with [FCScore 1.1.0](../releases/1.1.0.md). They are generated from the rules that FCScore scores with. Each page opens with the rulebook edition its quotations come from.

## What changed in 1.1

**F3A**

- The line into and out of each manoeuvre is judged over one second. The [heading](f3a.md#entry_track_z), [pitch](f3a.md#entry_track_y) and [roll angle](f3a.md#entry_roll) are now taken one second before the manoeuvre, and growth in the error is charged from there to the start and over the first second after the manoeuvre. Before, only the last instant before the manoeuvre was checked.
- The line [before a spin](f3a.md#prespin_track_y) is judged over the last 20 m, and at least 3 seconds, instead of the last 5 seconds.
- The [nose drop](f3a.md#drop_pitch_rate) at the start of a spin is no longer measured after the nose has dropped by 7.5°. New checks ask that [the nose and wing drop together](f3a.md#spin_wing_lag).
- The line after a spin is judged first by where the nose points and then by the flight path, as the line after a stall turn already was, and any [flight path error left at the changeover](f3a.md#spin_exit_track_pitch) is charged. The same is now charged [after a stall turn](f3a.md#stallturn_exit_track_pitch).
- The height of a stall turn is judged separately at the [start](f3a.md#height) and at the [end](f3a.md#exit_height) of the turn, with a larger allowance at the end.

**IMAC, IAC and CIVA, power and glider**

- A [snap must break the right way](IMAC.md#pos_break_pr): towards the canopy for a positive snap and towards the wheels for a negative one.
- [Loop radii](IMAC.md#inter.loop_radius) and [line lengths](IMAC.md#inter.line_length) are compared with the first one in the manoeuvre instead of the one before, in schedules built since 1.1.
- The lines before the first manoeuvre and after the last one are judged over two seconds instead of one.

**All except the glider rules**

- New checks for a pause that is [too short](f3a.md#pause_short) or [too long](f3a.md#pause_long), for [no line before or after a roll](f3a.md#pad_short), for a [line that is much too short](f3a.md#line_short), and for a [snap](f3a.md#snap_delay) or [spin](f3a.md#spin_delay) that is slow to start.

These checks fill gaps in the rules. A judge covers them with common sense, but they have to be described explicitly for a computer.

## Kinds of downgrade

- **Intra** (within an element): how well an element (line, loop, roll, and so on) is flown, or several neighbouring elements that are judged as one.
- **Box** (positioning): where the manoeuvre sits relative to the judges and the box.
- **Inter** (between elements): how consistent elements are with each other within a manoeuvre, for example matching loop radii or roll rates.
- **Sequence-level score**: IAC, CIVA and IMAC judges give each sequence one extra mark for placing the manoeuvres in the box, weighted by its own K factor like an extra manoeuvre (Presentation in IAC, Positioning in CIVA, Airspace Control in IMAC). For these rulesets the positioning (box) downgrades of every manoeuvre are added up into this one score instead of being taken off each manoeuvre, and the ruleset's page describes it under *Sequence-level score*. F3A has no such score: its manoeuvres keep their box downgrades.

## Reading a description

Each downgrade has a short summary and, under *Details*, a longer explanation. Together they say:

- **What is measured**: the quantity FCScore extracts from the flight, such as a heading error or a radius.
- **Where**: the region of the element the measurement applies to, for example the whole element or only its end.
- **Visibility**: how much the measurement is discounted when the error is hard for a judge to see, for instance along the line of sight, or high or wide in the box. Several things can count at once: the direction of the error, how the aircraft is turned towards the judge, its position in the box, how easy the line or bank angle is to picture, and how much of a loop or roll was flown. Many downgrades also have a fixed balancing factor. Small errors are reduced the most, and errors of 90° or more in track, attitude or roll angle are counted in full. See [Visibility](../process/visibility.md).
- **Criteria**: how the (visibility scaled) measurement is turned into a downgrade in points.

Where a downgrade is an FCScore approximation rather than an explicit rule, the description says so or has no rulebook quotation. Quoted rulebook extracts are verbatim and are linked to the *Rulebook references* section at the end of each page.

Every downgrade can be linked to directly by its key, for example `f3a/#inter.loop_radius`.
