<a href="/fcsdocsbase/instructions/scoring/load_flight_data/" target="_blank" rel="noopener noreferrer">Full instructions</a>

# Load flight data

Flights are now loaded from the **Flight** menu, not from a separate page.

- **Create**: choose an ArduPilot BIN file (or AcroWRX file). FCScore reads the file and shows its boot time, duration, logging rate and origin.
- Optionally add a Flight Coach JSON file to reuse its box and manoeuvre splits, then press **Continue to box setup**.
- BIN files should be logged at about 20 Hz. A warning appears below 18 Hz.
- FCScore checks whether your logger lost track of the aircraft, and lets you choose a repaired version before you score if it clearly did. See <a href="/fcsdocsbase/instructions/scoring/log_repair/" target="_blank" rel="noopener noreferrer">Repairing a Log</a>.
- If the recording is already in the database, the form says so and offers to open the stored flight. When the log is long enough to hold another sequence, you can score that one instead. **Continue to box setup** waits for this check.
- **Import** loads a BIN with a saved analysis (AJSON) file.

Next step: set the box at [the Box page](/fcscorebase/flight/new/box)
