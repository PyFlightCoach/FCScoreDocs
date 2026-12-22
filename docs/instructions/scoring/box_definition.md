# Set Up The Box

The box page shows your flight in a 3D view with a **Box** panel on the left. The box position and heading matter: positioning scores and the manoeuvre alignment depend on them.

## Choosing the box

Use **Input Mode** to describe the box in one of four ways:

| Input mode | What you provide |
|---|---|
| Flight Coach Sites | Pick a known flying site from the list. |
| Pilot, Centre | Latitude, longitude and altitude of the pilot position and of the centre of the box. |
| Pilot, Heading | Latitude, longitude and altitude of the pilot position and the box heading. |
| F3A Zone / FC JSON File | **Select Box File**: an F3A zone file or Flight Coach JSON file. |

Warnings appear if the box is more than 500 m from the position in the BIN file, or if the box elevation differs from the BIN landing elevation. When the second warning appears with a BIN file, **Reset elevation** sets the box elevation to the BIN value. The panel also shows the ground elevation looked up for the box.

Other controls:

- **Open map view** shows the flight on a map with the box, so you can drag it into place.
- **Reset box** returns to the box the flight was loaded with.

## Moving on

Click **Score**. The "Score flight" window offers two routes:

- Choose the schedule(s) you flew and click **Start segmentation and scoring**. FCScore finds the manoeuvres itself. See [Define The Manoeuvres](manoeuvre_segmentation.md) and [Scoring against several schedules](multiple_schedules.md).
- Click **Split manoeuvres manually** to mark each manoeuvre yourself.

For AcroWRX files that carry their own sequence, a **Split and score AcroWRX sequence** button is also offered, with a category choice (primary to unlimited).

You can come back to the box at any time from the Flight menu (**Box**). For a flight that is already split, **Score with this box** keeps the splits, scores the manoeuvres again in the moved box and opens the results. If you have not moved the box, **Back to results** returns to them. {coming-soon}

## Marking the box at the field with the Flight Coach app { #field }

The Flight Coach app makes a box on the phone, in **Boxes**, **New box**, in four ways. The box is kept on the phone and chosen when you score a log there.

| Way | What it does |
|---|---|
| **Walk it** | Mark the pilot position, walk out towards the box centre and mark that. A satellite map shows your position as it settles, with its accuracy beside the **Mark** button, which is green when the position is good. The page tells you how far out to put the centre point for the accuracy you have, and shows the error in the box direction as you walk. |
| **From a log** | Pick a log in which the aircraft marked the two points itself (a spare switch flicked on the pilot position and again towards the centre, or the aircraft left standing still at each for 5 seconds). The aircraft's GPS gives the positions. |
| **From a previous flight** | Choose a flight you have uploaded to Flight Coach Score: the box that flight was scored in is used again, as it was stored (not points found again in the log). For flying where you flew before. |
| **Manual** | Type the origin (the pilot or judge position: latitude, longitude, and the height if you know it) and either a point on the centre line or the heading from the origin to the centre, or place the box on a map by dragging it into position and turning it. |

### How accurate the marks need to be { #accuracy }

The box faces from the pilot position towards the second mark, so the direction is only as good as the two positions and the distance between them. The error in the direction is about the two positions' combined error over the distance between them: **atan(√2 × accuracy ÷ distance)**, taking both marks at the accuracy shown and their errors as independent. The table gives it, and the worst case, the errors opposite, is up to √2 times more:

| Accuracy at each mark | Marks 30 m apart | 60 m apart | 100 m apart | 150 m apart |
|---|---|---|---|---|
| 1 m | 2.7° | 1.4° | 0.8° | 0.5° |
| 2 m | 5.4° | 2.7° | 1.6° | 1.1° |
| 3 m | 8.0° | 4.0° | 2.4° | 1.6° |
| 5 m | 13.3° | 6.7° | 4.0° | 2.7° |
| 9 m | 23.0° | 12.0° | 7.3° | 4.9° |

The distance matters as much as the accuracy, and 2 m is hard to reach at many fields, so **the app does not ask for a set accuracy. It tells you how far out to put the centre point for the accuracy you have.** For a direction good to 5° the distance is √2 × accuracy ÷ tan 5°, about 16 times the accuracy:

| Accuracy | Centre point at least |
|---|---|
| 2 m | 35 m |
| 3 m | 50 m |
| 5 m | 85 m |
| 9 m | 150 m |

The box centre itself is about 150 m from the pilot, and the best place for the centre point: even a 9 m position gives 5° there. In practice the errors at the two marks are largely the same (the atmosphere moves a GPS position the same way at both places, a short walk apart), and that part cancels in the direction, so the real error is smaller than the table. While you mark the centre, the app shows the error in the box direction for where you stand; you decide how far to go. The button turns green when it is 5° or better.

For the best position from a phone:

- Wait. The accuracy shrinks over the first half minute as the phone finds more satellites.
- Hold the phone flat, away from your body.
- Stand still.

Marking uses the position the phone has already settled on: if it has stopped changing when you press **Mark**, that position is taken at once. A position worse than 15 m is not marked (the direction would be poor even at the box centre); the app says so.

### If the phone is not accurate enough { #better-gps }

- **Plug in a flight controller.** If a flight controller is connected to the phone's USB port, the app connects to it by itself and uses its GPS instead of the phone's. A flight controller's GPS is more accurate, and it reports its own accuracy.
- **Use From a log.** The aircraft's own GPS marks the points. Mark the pilot position and the centre with the aircraft before the flight, then pick that flight's log. It is the most accurate way, and the same log can be scored.
- **Use From a previous flight** if you have flown at this field before and uploaded the flight: its box is already right.
- **Manual.** If you already know the coordinates, for example from a map or a surveyed site, type them in.
