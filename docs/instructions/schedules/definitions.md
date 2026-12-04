# How a Manoeuvre is Defined

This page explains what the settings of a manoeuvre mean, so that you can read a schedule and edit one with confidence. The [Analysis Process](../../process/index.md) pages go further into how each part is measured and scored.

A manoeuvre is defined by four things:

1. **Manoeuvre info**: its names, K factor, where it starts and ends, and whether it is a centre figure.
2. **Elements**: the lines, loops, rolls, snaps, spins and stall turns it is made of, in order.
3. **Manoeuvre parameters**: the sizes and rates that are shared between elements and must match, and the choices the pilot may make.
4. **Options**: whole alternative versions of the figure, when the rules allow more than one.

From these FC Score builds the template, the ideal flight path of the figure, and the list of downgrades that apply to it under the schedule's rules.

## Manoeuvre info

| Setting | Meaning |
| --- | --- |
| **Short Name** | The name shown in tables, results and leaderboards, for example "M3" or "hSqL". Short names must be different within a schedule. |
| **Long Name** | A descriptive name, for example "Half square loop on corner". Figures read from OLAN or picked from the catalogue get one automatically. |
| **K Factor** | The difficulty coefficient. The flight total is the sum of K × figure score (plus the presentation score, for the rules that have one). |
| **Entry** and **Exit** | Where the figure starts and ends; see below. |
| **Position** | **CENTRE** or **END**. F3A schedules alternate centre figures, flown in front of the judges, and turnaround figures, flown at the ends of the box. A centre figure is judged on how well it is centred (see [Centring](#centring)). |
| **Relax back box downgrade** | Turns off the downgrade for flying out of the back of the box for this figure, when the figure itself extends more than 20 m in depth. Use it for figures that travel across the box, where the rules accept that the back can be reached. |

### Entry and exit

The entry and exit each have:

- **Height**: **BTM** (bottom), **MID** (middle) or **TOP** of the box. The heights are where the figure should start and finish, and they connect: a figure that ends at the top should be followed by one that can start at the top. They also set how high the template is drawn. See [Figure Heights and Sequence Layout](layout.md).
- **Direction**: **UPWIND**, **DOWNWIND** or **CROSS** (across the box, towards or away from the pilot). Upwind and downwind are relative to the direction the sequence is flown, which is worked out from your flight, so the same schedule can be flown left to right or right to left.
- **Orientation**: **UPRIGHT** or **INVERTED**.

Any of them can be **Infer**, which means it follows from the previous figure or from the figure's own shape. When you add a manoeuvre after another, its entry is set from the previous exit. After you change a figure, the entry of the next one is corrected to follow it.

A figure that **enters across the box** can usually be flown with its rolls turning either way, and only some of those choices bring it back along the box in the direction the schedule needs. For these figures the exit direction decides the roll directions; the editor shows a note, and a warning when no choice reaches the exit you set. **Preview entry** with **Out → in** and **In → out** shows the figure for each way of entering.

### Centring

For centre figures you can mark what should be in front of the judges:

- **Centred** on an element: that element, or the point **at** a fraction along it (0 is its start, 1 its end), should be on the centre line. A single roll on a line is centred at 0.5 of its roll.
- **Centre pair** on two elements: the point halfway between them should be on the centre line. Mark exactly two elements, or none.
- A **Centre** point added between elements marks the boundary between them as the centre.

If nothing is marked, the middle of the figure's extent is used. The [Positioning](../../process/box.md) page explains how the centring downgrade is worked out.

## Elements

Elements are the building blocks of a figure, flown one after another. The kinds you can add are:

| Element | What it is | Main parameters |
| --- | --- | --- |
| **line** | A straight line, without rolls. | length, speed |
| **roll** | A line with one or more rolls, point rolls or snaps on it, with lines before and after them. | rolls, line length, roll rate, pause length |
| **snap** | A line with a snap roll on it. | rolls (the turns of the snap), break angle, snap rate |
| **loop** | Part of a loop, or a whole loop, with or without rolls on it. A turn in the horizontal plane is a loop with **ke** (knife-edge) set. | angle, radius, rolls |
| **stallturn** | A stall turn (hammerhead): stop, pivot 180° and go back the way you came. | yaw rate |
| **spin** | A spin with its entry and recovery. | turns, rate |
| **tailslide** | A tail slide. | direction, rate |

Every element joins smoothly to the next, so a figure such as a half square loop is: line, loop of 90°, line (with rolls), loop of 90°, line. The first and last lines of a figure are its entry and exit lines. They connect it to the figures either side, so their length is not compared with the figure's other lines.

Each element shows **Required Parameters**, which every element of that kind needs, and **Optional Parameters**, which have defaults from the rules. A value that differs from the default is highlighted. Angles are in radians in the element fields, for example 1.5708 for a quarter loop, and lengths in metres. Rolls can be written in several ways:

- **value**: the roll angle, for example 6.283 for one full roll, or −3.142 for a half roll the other way,
- **point**: a point-roll code `NxM`, N points of 1/M of a roll each: `4x4` is a four-point roll, `2x4` a half roll in two quarter points,
- **array**: a list of separate rolls with pauses between them, for example a half roll followed by an opposite half roll,
- **MP**: a manoeuvre parameter, so that the roll direction can be a pilot's choice (see [Combinations](#combination-parameters)).

The **rolltype** of a roll element says what each roll is: `r` for a roll, `s` for a positive snap, `n` for a negative snap, one letter per roll.

## Manoeuvre parameters

The rules ask for parts of a figure to match: the two loops of a Cuban eight should be the same size, the lines either side of a roll should be the same length, two half rolls in one figure should be flown at the same rate. In FC Score each of these is a **manoeuvre parameter**. An element uses a parameter instead of its own value, and every element that uses one parameter is compared with the others when the flight is scored. A mismatch is an *inter-element* downgrade; see [Inter Element Assessment](../../process/inter.md).

There are two kinds.

### Comparison parameters

A comparison parameter is a size or rate that should be the same everywhere it is used. The rule set provides the common ones, with their default values, for example:

| Parameter | Meaning (IMAC defaults) |
| --- | --- |
| `loop_radius` | The radius of loops that must match (70 m). |
| `line_length` | The length of lines that must match (99 m). |
| `roll_rate` | The rate of rolls that must match (2.8 rad/s). |
| `point_length` | The pause between the points of a point roll (7 m). |

F3A has more, such as separate rates for part rolls and full rolls, and `speed`, which is compared but never marked down.

The default value only sets how big the template is drawn; it is not what you are judged against. When your flight is scored the template is redrawn at the sizes you flew, and only the differences between the elements that share a parameter are marked down. A Cuban eight flown with two 60 m loops is not marked down for not being 70 m, but one flown with a 60 m and an 80 m loop is.

Sizes that are not linked are free: an element with its own value, rather than a parameter, is drawn at that value and never compared.

You can add your own comparison parameter when two parts of a figure should match but the rule parameters do not express it, for example two particular lines in a figure that are not the figure's other lines. **Add comparison parameter** asks for a **Name** (letters, digits and underscores), what it is **Judged like** (a rule parameter, whose downgrade it uses) and a **Value**. Then choose it as the **MP** in the elements that should match.

### Combination parameters

A combination parameter is a choice the pilot may make, usually the direction of rolls. It holds a list of alternatives, labelled A, B, C..., and each alternative gives a value for each element that uses it. For example, a figure with two half rolls that may be flown either way, as long as the second undoes the first, has a combination with two alternatives:

- A: +½, −½ (right then left),
- B: −½, +½ (left then right).

When a flight is scored the alternative closest to what you flew is chosen, so you are not marked down for choosing B. The chosen alternative (the one with its radio button set) only decides which way the template is drawn in the schedule views. Typical uses are:

- roll directions, when the rules leave them to the pilot,
- the direction of a rolling turn or rolling circle,
- the exit direction of a figure that enters across the box (marked **set by entry direction**).

Figures read from OLAN, and catalogue figures, get their combinations automatically. Create one by hand with **Create Parameter** under **Combination Parameters**; the edit window explains each field. A combination cannot be deleted while an element uses it.

## Options

Some figures may be flown in genuinely different ways, where the rules give the pilot a choice of two versions of a figure that differ in more than the direction of a roll. These are stored as **options** of one manoeuvre, each a complete definition. **Select Option** shows each in turn. When a flight is scored each option is tried and the one that matches best is scored, as with combinations. Options are created by the rule sets and the importers; they cannot yet be added or deleted in the editor.

## Where the downgrades come from

You do not choose the downgrades. They come from the rule set, based on the elements: a line gets track, roll angle and speed downgrades, a loop gets roundness and track downgrades, and so on. The [downgrade reference](../../downgrades/index.md) lists them for each discipline. What the definition decides is which elements there are, what sizes they share and what choices are allowed, so a wrong definition gives wrong downgrades: a line that should be compared with another but is not, or a roll the pilot may fly either way that is marked down when flown the other way. Check a new schedule by scoring a flight or two of it before it is used for a competition.
