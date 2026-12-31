---
status: coming-soon
---

# Live scoring

Scores each manoeuvre a few seconds after it ends, while you fly, from your aircraft's telemetry radio. Open it from **Live scoring** in the flight menu, once you are signed in.

## What you need
- An ArduPilot aircraft with a MAVLink telemetry radio, and its ground end plugged into your computer.
- A browser that can use a serial port, such as Chrome or Edge on a computer. Where the browser cannot, only the replay of a recorded flight is offered.

To try the page without a radio, choose the replay under **Telemetry** and press **Open the replay**.

## Setting up
1. Choose your radio under **Telemetry**. **Telemetry settings** has the radio speed, aircraft ID, update rate and messages. Leave them as they are unless you have a reason to change them.
2. Choose the **box**, then press **Connect**.
3. Choose the **schedule**. To use it without internet, make it ready first: the page tells you what is missing.
4. Say whether this is **Practice** or **Competition**, and who to show it to: a **Coach or caller** sees scores with their reasons, **Spectators** see a large screen of scores without coaching details.
5. Check the aircraft is where you expect it in the box, then press **Start live scoring**.

## While you fly
Scores appear in the list and at the bottom of the screen. A score marked as one that can still change is not final. Watch the signal strength: if radio data is lost, a manoeuvre may have no score. Press **Finish flight** when you are done.

## Afterwards
Live scores come from radio data and are **preliminary**. The flight is kept on this device, under **Flights on this device**.

1. When you have internet, choose your aircraft, privacy and comment, and press **Upload as preliminary**.
2. **Link the flight's log (BIN)** to get the final score. Let FCScore look for it in your log folder, or choose the files yourself. If it is not certain which log it is, it asks you.

A preliminary flight cannot be entered in a competition. **Delete from this device** removes the copy kept here.
