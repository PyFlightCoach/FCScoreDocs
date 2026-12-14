# Wind, Gusts and the Calm-Air Estimate

FCScore estimates the wind and the gustiness of the air from the flight itself, and shows them beside each flight. From the two it gives a **calm-air estimate**: what the score might have been in calm air. The estimate is extra information only. It never changes the score or competition results, and leaderboards are ranked by the score unless you choose to rank them by the calm-air estimate.

## Wind estimate

The wind is worked out from how the aircraft moves over the ground. An aeroplane flies along its own nose, give or take a little sideslip, so the difference between where it points and where it goes is the wind. FCScore fits one steady wind to the whole flight. No airspeed sensor is needed.

It is shown as an arrow pointing the way the wind blows, coloured from blue (light) to red (strong), with the speed in m/s. It appears in **Info** on the results page and in the flight tables of the database. A dot means less than 1 m/s.

The estimate assumes no sideslip, so treat it as a guide to the conditions, not a measurement to the nearest m/s.

## Gust estimate

Gusts are measured from the aircraft's response to the air on the straight, steady parts of the flight: sudden sideways and up-and-down movements that the aircraft's own flying does not explain. These are summed into one number for the flight, the **eddy dissipation rate (EDR)**, the standard measure of turbulence intensity used in aviation, in m<sup>2/3</sup>/s. It is shown in **Info** on the results page and in the flight tables of the database.

The icon is a line that gets more jagged as the air gets rougher. Hover over it to see the EDR and how much the wind across the flight path changes over 50 m of flight (about six times the EDR, in m/s). The bands are:

| Level | EDR | Icon |
| --- | --- | --- |
| Calm | below 0.07 | straight line |
| Light | 0.07 to 0.10 | gentle wave |
| Moderate | 0.10 to 0.14 | zig-zag |
| Rough | 0.14 to 0.18 | strong zig-zag |
| Very rough | 0.18 and above | very strong zig-zag |

Most flights read light or moderate. The bands are coarse: the measurement is not precise enough to tell neighbouring levels apart, so a flight at 0.09 and one at 0.11 may have been flown in much the same air. The difference between calm and rough is real.

The gust estimate is worked out over the whole sequence. It is marked **low confidence** when there is less than about 30 seconds of straight, steady flight in total, or when the sideways and up-and-down measurements disagree (the lower of the two is then shown).

AcroWRX flights get no gust icon. Their data gives only the up-and-down measurement and it has not yet been checked against conditions, so it would be misleading.

## Calm-air estimate {coming-soon}

Rough air and wind cost points. The aircraft is knocked about, the pilot has more to do, and the errors get larger. FCScore charges those errors like any others, as a judge would: the score is what was flown. The calm-air estimate is shown beside the score to say how much of what was lost the conditions probably cost.

It is shown below the total in the **Sequence Results** table as **Calm air: points (percentage)**, and as **Calm-air estimate** in **Info**, with the conditions factor. Hover over it to see how much of the factor came from gusts and how much from wind.

In the leaderboard and the flight tables of the database it is the small number under the score. The leaderboard options include **Rank by calm-air estimate**: the table is then ordered and numbered by the estimate, which becomes the main number with the score under it. A flight with no estimate is ranked by its score. Use it to see who flew best once the conditions are allowed for; the score is still what counts.

### How it is worked out

The points lost (the maximum minus the score) are divided by a **conditions factor**:

```
factor = 1 + gust weight × (doublings of EDR above a reference level) + wind weight × wind speed
calm-air estimate = maximum − (maximum − score) / factor
```

So each doubling of the gust level above the reference adds the same share to what the conditions are expected to cost, and so does each m/s of wind. Because the estimate scales what was lost, a better flight gains fewer points and nothing can go above the maximum. Break penalties are not caused by the conditions, so they are taken off after the estimate.

### Where the weights come from

The weights were measured from FCScore's own scores: how much the same pilot's scores fell from calm days to rough or windy ones. Measured within the same pilot alone the cost is larger. Measured within the same pilot and the same schedule it is smaller. The factor sits between the two.

Keep in mind:

- It is calibrated against FCScore's scoring, not against judges.
- Most of the flights were F3A. IMAC and IAC flights were too few to check it separately.
- A pilot's scores vary from flight to flight by more than the estimate usually adds, so it says little about a single flight. It is most useful when comparing flights flown in very different conditions.

### When it is not shown

- With no gust estimate.
- With no wind estimate.
- For AcroWRX flights, which have not been calibrated.
- For single-figure leaderboards.
