# Understanding the Results

Click a manoeuvre in the [results table](../scoring/results.md) to open its detail view. This page explains how to read it. For how the scores are calculated see [How it works](../../process/index.md); for what each downgrade measures see the [downgrade reference](../../downgrades/index.md).

## The manoeuvre view

The flown manoeuvre is drawn in 3D. The **Manoeuvre Results** panel on the left contains:

- **Back to sequence** and the previous and next manoeuvre buttons.
- **Adjust segmentation**, which opens the [element segmentation](element_segmentation.md) tools.
- A gear menu with preferences: **Auto-advance to the next manoeuvre** (moves on when playback reaches the end), **Show active element downgrades**, **Show template** (the ideal manoeuvre drawn for comparison) and, when a comparison flight is loaded, **Show comparison flight**.
- The manoeuvre **Total**, with the comparison flight's beside it when one is loaded.
- **By type**, the list of faults that cost points.
- **All downgrades**, one list of every downgrade. {coming-soon} Until then there are three score buttons instead: **intra**, **inter** and **Box** (positioning).

While the analysis is running the panel shows its stage ("Analysis running: Aligning 3/6"), or "Waiting for analysis" if it is queued.

## By type

![A manoeuvre with its downgrades listed by type](../images/manoeuvre_by_type.png)

The list shown first. It groups the downgrades by the fault they describe, such as rolls or loop shape, and each type has its own 3D view and charts. See [Downgrade types](types.md).

## All downgrades {coming-soon} { #all-downgrades }

![All downgrades of a manoeuvre](../images/manoeuvre_all_downgrades.png)

Every downgrade of the manoeuvre, with the points lost for each, under the three scores that make up the total:

- [Intra downgrades](intra.md): how well each element was flown.
- [Inter downgrades](inter.md): how well the manoeuvre compares with the schedule, for example sizes and angles between elements.
- [Positioning downgrades](positioning.md): where the manoeuvre was flown in the box.

Each heading shows the points that score takes off. Narrow the list with the two menus above it, by kind and by element.

In IMAC and IAC the line between two figures is judged with the later one. When points move between figures, rows under **Intra** show what was handed on to the next figure and what came from the one before. Where box placement is scored once for the whole sequence, the **Box** heading says which score it counts in.

This list replaces the separate **intra**, **inter** and **Box** buttons. Where you still see those buttons, click one to list the downgrades that make up that score.

## Inspecting a downgrade

Click a row in the table to select that downgrade. The 3D view marks where the loss occurred, and a panel at the bottom shows its description and the judging guide text for the rule set. Scrub the playback to follow the aircraft. With **Show active element downgrades** on, an overlay lists the downgrades that apply at the aircraft's current position; click one to select it.

## The analysis settings

Analysis version, difficulty and truncation are set from the **Analysis** menu on the sequence page, or from **Info**. See [Results](../scoring/results.md).
