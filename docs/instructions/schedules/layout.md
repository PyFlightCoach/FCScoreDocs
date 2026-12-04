# Figure Heights and Sequence Layout

A sequence is flown as one continuous flight: each figure starts where the previous one ended, and the whole sequence has to fit in the box. A figure on its own can be drawn at any size, but in a sequence its sizes and heights depend on its neighbours. FC Score helps with this in two ways:

- **Figure heights** say which entry and exit heights each figure can be flown with, and warn when neighbouring figures do not connect.
- **Sequence layout** works out sizes and heights for the whole sequence so that it fits in the box, and draws it.

Both change only how a schedule is drawn: the template sizes, the stored heights and the chosen combination alternatives. Sizes are not judged, because each flight is compared with a template redrawn at the sizes the pilot flew. But the drawn schedule is what pilots look at, and it is FC Score's first guess at the shape of the flight when it looks for the elements, so a schedule drawn like the sequence pilots really fly is easier to read and is split more reliably.

Both features are being switched on in stages, so the buttons may not be available to your account yet.

## Figure heights

The box has three heights for the start and end of a figure: **bottom**, **middle** and **top**. A figure can only be flown between some of them. For example (F3A, upright entry):

- a roll on a line starts and ends at the same height: bottom to bottom, middle to middle or top to top,
- a half loop goes up: bottom to middle, bottom to top or middle to top,
- a half Cuban eight comes out lower than it went in: bottom to bottom, middle to middle or middle to bottom, with tight loops and a long line.

FC Score works out each figure's possible pairs by fitting the figure into the box between each pair of heights, at sizes within the range the rules allow. Each possible pair is stored with the sizes that achieve it. A pair that is possible only with a very large loop, a very long line or very fast rolls, or only by leaving the box, is marked **awkward**. Where a catalogue figure's description states a height ("from top"), only the pairs it allows are kept.

The heights of figures read from OLAN, picked from the F3A catalogue or stored in the database have been worked out already.

### In the manoeuvre editor

Open a manoeuvre; **Boundary heights** lists its pairs, for example "bottom to middle", with **awkward** where it applies and **in use** on the pair the figure is set to.

- **Use** on another pair sets the figure's entry and exit heights, its sizes and its combination choice to those of that pair. Click **Update** to rebuild the figure, then **Patch** to save.
- **Derive heights** works out the pairs for the figure as it is now. Use it after building or changing a figure by hand. It takes a few seconds.
- If you change the figure's shape, **Update** drops its pairs, because they no longer apply. Derive them again.

The messages mean:

- **Not derived for this figure.**: no pairs have been worked out yet.
- **No entry and exit heights were found that fit this figure.**: the figure does not fit the box at any pair at the allowed sizes. Check it for a mistake.
- **The heights set in the manoeuvre info are not one of these pairs.**: the entry and exit heights in **Manoeuvre Info** cannot be flown with this figure.

### Warnings in the schedule

On the **Edit** tab a yellow warning triangle beside a figure means that it cannot be entered at the height the previous figure exits, that its own heights are not one of its pairs, or that its pair is awkward. Fix it by choosing another pair for this figure or the previous one, or let the layout choose.

## Sequence layout

The **Layout** tab works out a layout for the whole schedule: a height for every boundary between figures, and sizes for every figure, so that the sequence fits the box and looks like a well-flown sequence. It needs every figure to have its Aresti data, which figures read from OLAN or picked from the catalogue have. It shows the result first; nothing changes until you accept it.

### What the layout aims for

- **The box.** Every figure stays inside the box, with a margin from its edges.
- **Heights.** Figures start and end at the bottom, middle or top. The layout prefers the bottom, then the top, and uses the middle only where the sequence needs it, looking ahead at the figures still to come.
- **Sizes.** Each size stays between half and twice the rule set's normal value, and as close to normal as the box allows. Loops that should match stay the same; the layout prefers to change line lengths rather than loop radii. Rolling loops and rolling circles are drawn larger than plain loops, as they are flown. IMAC lines are drawn 120 m long.
- **Gaps.** Figures are joined by a connecting line of at least one second.
- **Position.** For F3A, centre figures are centred in front of the judges and turnarounds go to the end of the box they are flying towards. IAC, CIVA and IMAC sequences do not say which figures are centre figures, so the sequence as a whole is balanced about the centre of the box.
- **Depth.** F3A figures start and end on a plane 160 m out. IAC, CIVA and IMAC figures are kept at least 50 m behind the front of the box.
- **Choices.** A figure that may turn either way, such as a rolling circle, turns away from the pilot, and spins start at the top. The layout chooses each figure's combination alternative to suit.

### Running it

On the **Layout** tab:

- **Starting sizes**: **Builder defaults** starts from the rule set's normal sizes; **Current schedule values** starts from the sizes the figures have now. Use the current values to tidy a schedule you have already adjusted by hand.
- **Direction**: **Left to right** or **Right to left**, the direction the first figure is flown.
- Click **Automatically fix layout**. A progress bar shows the stages (preparing the figures, choosing the heights, fitting sizes and positions, checking the result). It takes up to about a minute; if the analysis server is busy you are asked to try again.

The result says **Layout passes physical checks.**, or **No feasible layout found; the schedule view is unchanged.** with the reasons listed. The layout is checked after it is found: every figure is drawn again at the new sizes and tested against the box.

**Show** switches the 3D view between **Proposed layout (blue)**, **Current sizes, chained (grey)**, **Both together** and **Original schedule view**, so you can compare the layout with the schedule as it is.

If no layout is found, look at the reasons: usually one figure is too big for the box at any height, or a figure has a mistake. You can fix the figure and run the layout again.

### Accept layout

**Accept layout** copies the layout into the schedule: for each figure that changed, its sizes, its entry and exit heights and its combination choices. Each changed figure is rebuilt as if you had clicked **Update**, and the schedule is then saved as if you had clicked **Patch**. The message says how many figures changed.

- A new schedule is only changed in the editor; click **Post** on the **Properties** tab to save it.
- If you cannot save the schedule, it is only changed in the editor.
- If saving fails, the layout stays in the editor; click **Patch** on the **Properties** tab to try again.
- If the schedule was changed after the layout was run, you are asked to run the layout again.

The result is kept while you open and close figures, but any change to the figures clears it. A layout is never applied by itself: running it never changes the schedule until you accept it.
