# Editing a Schedule

Open a schedule from the **Schedules** page (click its row, then **Edit manoeuvres**). Its page has a 3D view of the sequence and a **Schedule** menu with tabs; [Schedules](index.md#a-schedules-page) describes the page and who may change what. If you may not edit the schedule, every field is read only and the buttons that change it are hidden.

Changes are made in two stages:

- **Update** (in the manoeuvre editor) rebuilds a figure from what you changed and redraws it. It is kept in your browser only.
- **Patch** (on the **Properties** tab) stores the whole schedule, with every figure you updated, and rebuilds the models used for scoring.

Until you Patch, nothing is stored, and closing or reloading the page loses the changes.

## Properties

The **Properties** tab has the buttons that act on the whole schedule, and the schedule's properties.

- **Patch** saves the schedule (**Post** for a schedule that has never been saved). It stores the schedule and every manoeuvre, rebuilds each manoeuvre's models, redraws the Aresti sheet from catalogue drawings where there are any, and reloads. It shows each step while it runs.
- **Clear** closes the schedule in the editor without saving.
- **Aresti** and **Definition** (administrators) download the schedule's figures and its full definitions as files.

Below them are the schedule's properties (see [Schedules](index.md#properties) for their meaning). Changed fields turn yellow.

- **Save** stores changed properties. It is shown to administrators and contest directors. Properties are stored separately from the figures: **Patch** does not save them, and **Save** does not save the figures.
- **Remove dates** clears the validity dates at once.
- **Delete** deletes the schedule after you confirm. A schedule with flights should normally be kept: the flights refer to it.

Renaming a schedule changes its address, so links to the old address stop working.

## The Edit tab

The **Edit** tab lists the manoeuvres with their number, name and K factor. Click a row, or a figure in the 3D view, to open it in the manoeuvre editor.

A yellow warning triangle beside a name means its heights do not work:

- it cannot be entered at the height the previous figure exits, or
- its entry and exit heights are not a pair it can be flown with, or
- the pair it uses is awkward (it only fits by leaving the box, or with very large loops, long lines or fast rolls).

Hover over the triangle for the reason. See [Figure Heights and Sequence Layout](layout.md).

Below the table are **Add Manoeuvre**, **Read OLAN** and, for F3A schedules, **F3A unknown catalogue**; see [Creating a Schedule](create.md#add-the-figures). New figures are added at the end; manoeuvres cannot be reordered, so add them in the order they are flown.

The bin icon deletes a manoeuvre after you confirm. This is stored at once, without Patch: the manoeuvre is removed from the database, the others are renumbered, and the entry of the next figure is corrected to follow the one before it.

## The manoeuvre editor

Opening a manoeuvre replaces the tabs with the **Manoeuvre** panel; **Back to schedule** returns to them. The 3D view highlights the figure. [How a Manoeuvre is Defined](definitions.md) explains every setting below.

### Buttons

- **Update** sends the figure to the analysis server, which rebuilds the definition and the template from your changes, and redraws it. The entries of the following figures are corrected to follow it. Use Update after each change you want to see, then Patch the schedule to store it.
- **Reset** undoes your changes back to the last Update.
- **Reload** loads the figure again from the database, dropping everything not stored.
- **Load Aresti** (figures not yet saved) copies a figure from another schedule; see [Creating a Schedule](create.md#add-a-manoeuvre-by-hand).
- **Patch** and **Delete** (administrators and contest directors) store or delete this one manoeuvre without saving the rest of the schedule. Click Update before Patch.

**Select Option** chooses between the [options](definitions.md#options) of a figure that has more than one. **Preview entry** (**Out → in**, **In → out**) draws a figure that enters across the box for each way of entering.

### Manoeuvre Info

**Short Name**, **Long Name** and **K Factor**; the **Entry** and **Exit** **Height**, **Direction** and **Orientation**; the **Position** (centre or end); and **Relax back box downgrade**. See [Manoeuvre info](definitions.md#manoeuvre-info).

### Boundary heights

The entry and exit height pairs the figure can be flown with, with **Derive heights** and **Use**. See [Figure Heights and Sequence Layout](layout.md#figure-heights).

### Manoeuvre Parameters

- **Comparison Parameters** lists the sizes and rates that are shared between elements. The pencil changes a value, which changes the size the template is drawn at. The bin returns a rule parameter to the rule's default, or deletes a parameter you added (not while an element uses it). **Add comparison parameter** creates a new one. See [Comparison parameters](definitions.md#comparison-parameters).
- **Combination Parameters** lists the pilot's choices. The pencil opens the alternatives (A, B, ...): the radio button chooses the one drawn, the value rows give each alternative's values, **Add an option** adds an alternative and the bin removes one. Click **Apply** to keep the changes; closing the window any other way discards them. **Create Parameter** makes a new combination. See [Combination parameters](definitions.md#combination-parameters).

### Elements

The figure's elements are listed in order, each with a summary. Click the arrow on an element to edit its **Required Parameters** and **Optional Parameters**. A number can be typed in, or linked to a manoeuvre parameter by choosing **MP**, so that it is compared with the other elements that use the same parameter.

- The buttons under the list (**Append** line, loop, roll and so on) add an element at the end; **Centre** adds a centre point.
- The **+** on an element inserts a new element above it; the bin deletes it.
- For a centre figure, each element has **Centred** and **Centre pair** with an **at** fraction; see [Centring](definitions.md#centring).

An element changed since the last Update is marked **Updated**. Values that differ from their defaults are highlighted.

Remember that the first and last elements of a figure are normally its entry and exit lines. When you build a figure by hand, start and finish with a line.

## Changing a schedule that has flights

The flights already scored keep their scores. But a flight that is analysed again later, and every new flight, is judged against the schedule as it is then. Changing only the sizes the figures are drawn at, for example by accepting a layout, matters little, because the template is redrawn at the sizes each pilot flew, though it can move where the elements of a flight are found. Changing elements, links, combinations or options changes what is judged, and so the scores. For a sequence already flown in a competition, create a new schedule rather than changing the old one, or ask an administrator.

## The Aresti and Figures tabs

**Aresti** shows the drawing of the whole sequence. **LTOR** and **RTOL** switch between the drawing for flying left to right and right to left; a direction marked **(none)** has no drawing.

- **Download image** (or **Download PNG** for a sheet put together from catalogue drawings) downloads the drawing shown.
- **Download PDF** downloads both directions as A4 pages.
- Editors can **Add drawing**, **Replace drawing** or **Remove** a drawing; see [Creating a Schedule](create.md#add-an-aresti-drawing).

**Figures** lists each figure with its number, name and K, and its drawing from the F3A catalogue. Click a drawing to see it larger. It appears for schedules whose figures come from the catalogue.
