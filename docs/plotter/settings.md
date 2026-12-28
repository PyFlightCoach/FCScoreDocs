# Sites and settings

## Schedule and site

After **Load BIN** the Plotter asks which schedule you flew and where. It picks the flying site from its list using the place where the logger was switched on (the *origin*).

If it finds none, or more than one, choose the site yourself. You can also:

- load an **F3AZone** file, for example one saved from the [map](../map/index.md);
- type the pilot and centre positions;
- press **Copy Origin** to use the origin as the pilot position.

The **pilot** position is where you stand. The **centre** position is any point straight out in front of you; further away gives a more accurate direction.

To have your site added to the list, send its details on the [site form](https://flightcoach.org/site-form/).

## Settings

**Settings** opens a panel to change the width of the ribbon, the size of the model and the speed of the animation. **Slow Graphics** helps on an older computer.

With a BIN file loaded, the panel also shows the logger's firmware and hardware, how many log messages were lost (fewer than 20 is best) and its main parameters. **Export Params** saves all the parameters in a file that Mission Planner can open.

## Position and attitude sources

A log holds more than one estimate of where the model was. The Plotter uses **POS/ATT/XKF1**, which is right for nearly every flight. For a log with gaps, switch on **SS** and load the BIN again to try another source (XKF1, POS/ATT or POS/XKF1) or a second IMU.
