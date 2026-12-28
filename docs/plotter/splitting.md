# Manoeuvres, graphs and comparing flights

## The timeline

The bar along the bottom divides the flight into the manoeuvres of the schedule. The Plotter does not find where each figure ends, so after **Load BIN** set them yourself. Press a name to show only that manoeuvre. With **Multi** switched on you can choose several.

With one manoeuvre chosen:

| Buttons | What they do |
| --- | --- |
| Blue arrows | Choose the previous or next manoeuvre |
| Green minus and plus | Move the end of the manoeuvre earlier or later, to correct the split |
| Orange arrows | Move the model to the start, back, forward or to the end |
| Red paper plane | Fly the model along the ribbon |
| Green arrow | Carry on into the following manoeuvres |

## Graphs

**Att** graphs roll, pitch and yaw against time, and **Vel** graphs speed.

![The attitude graphs below the timeline](images/graphs.jpg)

In the attitude graph roll is red, pitch blue and yaw green. 0 roll is level, upright or inverted, and ±90 is knife edge. Yaw is drawn at half its value to fit the same scale.

## Comparing two flights

**Open JSON2** loads a second saved flight and draws it behind the first. A template can be used the same way: tick **Load as JSON2** in the template window.

## Saving

**Save JSON** saves the flight with your manoeuvre splits and site, so you can reopen it or send it to someone. Keep the original BIN file too: it holds everything the logger recorded.
