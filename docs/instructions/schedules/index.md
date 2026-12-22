# Schedules

A schedule is the sequence a pilot flies, for example F3A P27 or IMAC Unlimited 2027 Known, written down in a form FC Score can analyse. When you [score a flight](../scoring/index.md) you choose the schedule you flew, and everything FC Score does after that depends on it: the schedule says which figures to look for, in what order, how big and how fast each part should be, what may vary and what must match, and which rules judge it.

These pages explain what a schedule is made of, how to find and read one, and how to create and edit one.

- [Creating a Schedule](create.md): start a schedule and fill it with figures from OLAN, an Aresti file, the F3A catalogue or by hand.
- [How a Manoeuvre is Defined](definitions.md): elements, parameters, combinations, options, entry and exit. Read this before editing figures.
- [Editing a Schedule](manage.md): the editor, saving, drawings and deleting.
- [Figure Heights and Sequence Layout](layout.md): fit the figures together and into the box.
- [Sealed Unknowns](sealed.md): score an unknown before it is released everywhere, without showing it to anyone who has not been given it.

## What a schedule holds

### Properties

Every schedule has a few properties that say what it is and who may use it.

| Property | Meaning |
| --- | --- |
| **Rules** | The rule set that judges it: F3A, IMAC, IAC, IAC Glider, CIVA or CIVA Glider, and their variants. The rules decide the downgrades, the box, the default sizes and speeds, and how figures read from OLAN are built. They cannot be changed after the schedule is created. |
| **Organisation** | The group the schedule belongs to under its rules, for example "F3A: AMA" or "IMAC". Schedules are grouped by organisation in the tables and on the leaderboards. |
| **Schedule Name** | For example "P27" or "Unlimited2027". The owner, organisation and name together make the schedule's address, so one owner cannot have two schedules of the same name in one organisation. |
| **Type** | **known**, **unknown**, **free_known** or **free_unknown** (older schedules may say **free**). For IMAC, IAC and CIVA the free types have no presentation score (below). |
| **Options** | Settings of the rule set. For IAC and IMAC this is the class (Basic or Primary up to Unlimited), which sets the size of the box the class flies in and the default presentation K. |
| **Presentation K** | Only for IAC (**Presentation K**), CIVA (**Positioning K**) and IMAC (**Airspace Control K**). The box deductions of all the figures make one sequence score from 0 to 10, which is added to the flight total with this K factor, as if it were one more figure. Empty or 0 means the schedule has no such score, and the box deductions are then taken off each figure instead. A new schedule gets the default K for its class, for example 15 for IMAC Unlimited. |
| **Visibility** | **Private** or **Public**. A private schedule can be seen only by its owner and by the directors of a competition with a round flown with it. New schedules start private, so you can finish them before anyone flies them. A **sealed** schedule is listed for everyone but shows its figures only to the people cleared for it; see [Sealed Unknowns](sealed.md). |
| **Validity** | **From** and **To** dates. They do not stop a schedule being used, but schedule tables show only the schedules valid today unless you choose **All**, and leaderboards list them first. Set them for a sequence that is flown only in some years, so that it drops out of the lists when it is replaced. |

### Manoeuvres

A schedule is a list of manoeuvres (figures), in the order they are flown. Each has:

- a **Short Name**, shown in tables and results, and a **Long Name**,
- a **K Factor**, which weights its score in the flight total,
- an **Entry** and an **Exit**: the height, direction and attitude it starts and ends with, and whether it is a centre or an end figure,
- a list of **elements**, the lines, loops, rolls, snaps, spins and stall turns it is built from, with their sizes,
- **parameters** that link the elements: sizes that must match (two loops of the same radius) and choices the pilot may make (which way to roll).

[How a Manoeuvre is Defined](definitions.md) explains each of these.

### What FC Score builds from it

From each manoeuvre FC Score builds a **template**: the ideal flight path of the figure at the sizes and speeds the definition gives. The template is drawn in the 3D view of the schedule editor, and when you score a flight it is what your flight is compared with. Before comparing, the template is fitted to the sizes you actually flew, so a figure flown larger than the default is not marked down for being large. Only the things the rules care about are judged: lines that are not straight, loops that are not round, sizes that should match but do not, and so on. See the [Analysis Process](../../process/index.md).

When a schedule is saved FC Score also builds, for each manoeuvre, the model used to find where each element of the figure starts and ends in your flight data ([element splitting](../../process/segmentation.md)). These models are stored with the schedule, which is why saving takes a little while.

!!! note "Schedules that already have flights"
    A stored schedule keeps the definitions it was saved with, so its flights keep scoring the same when FC Score is updated. If a release builds figures differently, the release notes say whether stored schedules were rebuilt. If you change a schedule that already has flights, the scores already shown do not change, but a flight analysed again afterwards, and every new flight, is judged against the changed schedule. Prefer a new schedule, or a copy, for a sequence that has already been flown in a competition.

## The Schedules page

Choose **Schedules** from the **Database** menu (the cylinder icon) in the top bar. Everyone can open it, including visitors who are not logged in.

The table lists one schedule per row:

- **Organisation**: a drop-down in the header filters the table by organisation.
- **Schedule**: the name. A drop-down in the header chooses **Current only** (the default), the schedules valid today, or **All**. With **All** the schedules valid today come first, then the others by how long ago they ended or how soon they start.
- **Type**: a drop-down filters by type.
- **Owner**: a drop-down chooses whose schedules are listed:
    - **Public**: every schedule you can see: the public schedules and your own private ones.
    - **Me**: only your own schedules.
    - **Admin**: only the schedules owned by the FC Score administrator account.
- **Flights**: how many flights in the database were scored against the schedule.
- **Validity**: the dates the schedule is valid for.

Private schedules are greyed and carry a **Private** badge.

The table remembers the filters you chose last, in this browser. The same filters are used by every schedule table, including the one you pick from when you score a flight. On a phone the filters are drop-downs above the table, and the owner and type columns are hidden.

Click a row to open the schedule's properties under it. From there **Edit manoeuvres** opens the schedule's own page. The properties can be changed here too (see [Editing a Schedule](manage.md#properties)).

**Create schedule** at the top right starts a new schedule; see [Creating a Schedule](create.md). It is shown when you are logged in.

## A schedule's page

A schedule's page shows a 3D view of the whole sequence, with a **Schedule** menu on the left. The menu has tabs:

| Tab | Shows | Who sees it |
| --- | --- | --- |
| **Properties** | The schedule's properties, and the buttons that save it. | Everyone; only editors can change anything. |
| **Edit** | The list of manoeuvres. Click one to open it in the manoeuvre editor. | Everyone; only editors can change anything. |
| **Layout** | The automatic sequence layout. See [Figure Heights and Sequence Layout](layout.md). | Logged-in users, when every manoeuvre has Aresti data. |
| **Aresti** | The sequence's Aresti sheet (the drawing of the whole sequence) for flying left to right and right to left, with downloads as an image or a PDF. | Everyone, when there is a drawing; editors can add one. |
| **Figures** | Each figure with its catalogue drawing. | Everyone, when the figures come from the F3A catalogue. |

The **Layout**, **Aresti** and **Figures** tabs and some of the buttons described in these pages are being switched on in stages and may not appear for your account yet.

If you can edit the schedule you start on the **Edit** tab, otherwise on the **Aresti** tab when there is a drawing. **Back to schedules** in the top bar returns to the list.

**Chain manoeuvres in view** (on by default) draws each manoeuvre starting where the previous one ends, as they are flown. Turn it off to see each figure from its own default starting point.

Click a manoeuvre in the table, or in the 3D view, to open it. The left menu becomes the **Manoeuvre** panel, and **Back to schedule** returns to the tabs.

## Who can do what

| | Visitors | Logged-in users | Owner of the schedule |
| --- | --- | --- | --- |
| See public schedules | yes | yes | yes |
| See private schedules | no | their own | yes |
| Create schedules | no | yes | |
| Edit manoeuvres and save the schedule | no | no | yes |
| Save changed properties (name, type, visibility, dates) | no | no | yes |
| Delete the schedule | no | no | yes |

The owner can also save or delete a single manoeuvre from the manoeuvre editor. Everyone who can see a schedule can open its figures and look at the settings; for anyone who may not edit, the fields are read only.

### Who may create a known schedule {coming-soon} { #who-may-create-a-known-schedule }

Only admins and users they allow can create a **known** schedule, or change another schedule's type to **known**. This keeps one official copy of each known sequence, so that everyone's flights of it are on the same leaderboard. Everyone else can create the other types: **unknown**, **free_known** and **free_unknown**. The same goes for a sequence you load to score a flight, for example from an AcroWRX file: it is saved as **unknown**, and is scored the same way.

Known schedules that already exist are not affected. Their owners can still edit them, and flights are scored against them as before.

If the known sequence you fly is missing, or you publish knowns for an organisation or a competition, ask the FC Score administrator to add it or to allow your account.
