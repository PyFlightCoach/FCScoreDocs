# Creating a Schedule

Anyone who is logged in can create a schedule, in any organisation, and becomes its owner. A new schedule is private until you make it public, so you can build and check it before anyone else sees it.

Creating a schedule has these steps:

1. [Create the schedule](#create-the-schedule) with its properties.
2. [Add the figures](#add-the-figures): read an OLAN string, pick F3A figures from the catalogue, or build them by hand.
3. [Check the figures](#check-the-figures) and fit them to each other and to the box.
4. [Save](#save).
5. [Add an Aresti drawing](#add-an-aresti-drawing), optionally.
6. [Try it with a flight and make it public](#try-it-and-make-it-public).

Before you start, check that the schedule is not already in the database: on the **Schedules** page set the owner filter to **Public** and look under the organisation.

## Create the schedule

On the **Schedules** page click **Create schedule** (shown when you are logged in). The **Create schedule** window first asks how you want to start:

- **Build manually**: an empty schedule, to which you add the manoeuvres afterwards.
- **OpenAero .seq file**: a sequence file saved from OpenAero. The rules, class and name are taken from the file.
- **Import an F3A unknown from a generator**: an F3A unknown you have already drawn, as a table, a file or a list of catalogue numbers.
- **Generate an F3A unknown**: draws a new F3A unknown with the settings you choose.

The next step asks for the schedule's properties. [Schedules](index.md#properties) explains what each one means.

- **Rules**: the rule set that judges the schedule. It cannot be changed later.
- **Organisation**: choose one, or **New organisation...** and type its name. An organisation belongs to one rule set; a name already used under other rules is refused.
- **Schedule Name**: for example "Advanced2027". You cannot have two schedules of the same name in one organisation.
- **Visibility**: starts as **Private**. Leave it until the schedule is checked.
- **Type**: **known**, **unknown**, **free_known** or **free_unknown**. Only admins and users they allow can create a **known** schedule; everyone else starts with **unknown**. See [Who may create a known schedule](index.md#who-may-create-a-known-schedule).
- The rule set's options, such as the class for IAC and IMAC.
- **Presentation K**, **Positioning K** or **Airspace Control K** for IAC, CIVA and IMAC. It is filled in with the default for the class when the class can be told from the options or the name. Change it if your rules differ, or empty it if the schedule should have no presentation score. Free types have none.
- **Validity**: **From** and **To** dates, optionally.

Click **Create**. The new schedule opens on its own page. A schedule built manually is empty. One made from a file or by a generator is saved with its manoeuvres, and is then laid out in the box for you. If no layout can be found, the schedule is kept and the **Layout** tab says why.

## Add the figures

Figures are added at the end of the schedule, in the order they are flown. There are four ways to add them, and you can mix them. Nothing you add is stored until you [save](#save).

### Read OLAN (IAC, CIVA and IMAC)

OLAN is the sequence notation used by [OpenAero](https://openaero.net), where most IAC, CIVA and IMAC sequences are drawn. Each figure is a short code, for example `2b.` or `-iv2f4-`. To get the OLAN of a sequence, open it in OpenAero and copy the text from the sequence field at the top.

Click **Read OLAN**, paste the string into **OLAN string** and click **Read OLAN**. FC Score reads the sequence on the analysis server and adds a manoeuvre for each figure, with:

- a descriptive long name, a short name from the OLAN figure (made unique within the schedule), and the K factor,
- the entry and exit height, direction and attitude worked out from the sequence,
- the sizes the rules require to match linked as [comparison parameters](definitions.md#comparison-parameters): the corners and sides of square and octagonal loops, the two loops of an eight, the lines of a figure that must be equal,
- the roll directions the pilot may choose as [combinations](definitions.md#combination-parameters), and positive (`f`) and negative (`if`) snaps,
- for a figure that leaves across the box, both possible exit directions as a combination, with the one OpenAero draws first.

If the string cannot be read, a red message says which figure is wrong and why, for example `Figure 2 "2x": "x" is not an OLAN figure`. FC Score cannot analyse the figures OpenAero has no Aresti number for (its Family 0, such as the wingover and the quarter clover), and a sequence holding one is refused with a list of them. Some figures are read with notes, listed in yellow under **Read with notes**: the figures are added, but check the ones the notes name.

When the schedule was empty, the OLAN string is stored with it, so the schedule can be read again later from the same string.

### F3A unknown catalogue (F3A)

For F3A unknowns, click **F3A unknown catalogue** to pick figures from the F3A unknown figure catalogue. It lists every figure in the catalogue with its number, description and K, and a drawing of the figure.

- Filter by **group**, by **Position** (centre figures, turnarounds or both), by **Entry height** and by **Entry orientation**, or type a number or part of the description.
- The position, entry height and orientation start from the exit of the last figure in the schedule: after a centre figure you see turnarounds starting at its exit height, and the other way round. The window says which figure they follow.
- Click a drawing to see it larger, for both directions. Click the figure's text to pick it.

When a figure can be flown with more than one exit height, FC Score asks which one you want and lists the possibilities. A height pair marked **awkward** can only be flown by leaving the box or with very large loops, very long lines or very fast rolls. If the figure cannot start at the height the previous figure ends, you are warned, and the schedule shows a warning until one of the two is changed. **Add figure** adds it; **Back** returns to the list.

A figure marked **unreviewed** has not yet been checked by hand against the catalogue drawing. Check its elements before you rely on it.

The figure keeps a reference to its catalogue entry, which the **Figures** tab and the Aresti sheet use to show its drawing.

### Add a manoeuvre by hand

**Add Manoeuvre** adds an empty figure called new1 (new2, ...) whose entry follows the exit of the previous one. Open it and build it from elements, as described in [Editing a Schedule](manage.md#elements) and [How a Manoeuvre is Defined](definitions.md#elements).

A manoeuvre that has not been saved yet also has **Load Aresti**, which copies a figure from another stored schedule: choose the schedule and the manoeuvre and click **Submit**. The figure's elements and parameters are copied, and it keeps its own name and entry. This is the quickest way to reuse a figure that is already defined.

## Check the figures

Look at each figure in the 3D view and in the manoeuvre editor:

- Is every element there, with the right rolls, in the right direction? Compare the view with the drawing of the sequence.
- Do the right sizes match? A figure read from OLAN or the catalogue has the rule set's links; one built by hand has only those you made.
- Does each figure start where the previous one ends? A yellow warning beside a figure in the **Edit** table means it cannot be entered at the height the previous one exits, or that its heights are not ones it can be flown with. See [Figure Heights and Sequence Layout](layout.md).

The figures are drawn at the default sizes of the rule set, so a sequence read from OLAN may not fit the box neatly. The **Layout** tab works out sizes and heights that fit the whole sequence into the box; see [Figure Heights and Sequence Layout](layout.md). This only changes how the schedule is drawn; it does not change how flights are judged, because the template is redrawn at the sizes each pilot flies.

## Save

Open the **Properties** tab and click **Post** (for a new schedule) or **Patch** (for one that is stored). Saving:

1. stores the schedule and each manoeuvre in order,
2. builds the models FC Score uses to find the elements of each figure in a flight, one manoeuvre after another,
3. draws the Aresti sheet from the figures, where they have drawings,
4. reloads the schedule.

The button shows each step as it goes, and the message **Schedule saved successfully!** when it is done. This takes a few seconds per figure. If the figures were saved but the models could not be built, the message says so. Flight analysis does not use the stored models until they are built, so save again before scoring flights against the schedule.

If saving a new schedule's figures fails, the schedule is removed again, so you do not leave a half-saved schedule behind.

## Add an Aresti drawing

The **Aresti** tab holds the drawing of the whole sequence, which pilots see when they open the schedule. If the figures come from the F3A catalogue, a sheet is put together from their drawings when you save. Otherwise add one yourself:

- Click **Add drawing** for the direction shown (**LTOR** for left to right, **RTOL** for right to left).
- Choose **File** and select an image (PNG, JPEG or WebP, up to 10 MB), or **Link** and give its https address.
- Fill in **Credit** (required; who drew it), and optionally a **Caption** and a **Source URL**.
- Click **Add**.

A drawing is stored as soon as you add it; it does not wait for **Patch**. **Replace drawing** and **Remove** change it. Pilots can download the drawing as an image or both directions as a PDF.

## Try it and make it public

Before others use the schedule, score a flight of it, if you have one (see [Scoring a Flight](../scoring/index.md)). Check that each figure is found, that the elements are split where you expect, and that no downgrade appears for something the rules allow, such as a roll flown in a permitted direction. Then make it public: open **Properties**, set **Visibility** to **Public** and click **Save**.
