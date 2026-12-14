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

You can come back to the box at any time from the Flight menu (**Box**).

## Marking the box at the field with the Flight Coach app {coming-soon} { #field }

The Flight Coach app makes a box on the phone, in **Boxes**, **New box**, in three ways. The box is kept on the phone and chosen when you score a log there.

| Way | What it does |
|---|---|
| **Walk it** | Mark the pilot position, walk out towards the box centre and mark that. A satellite map shows your position as it settles, with its accuracy beside the **Mark** button, which is red until the position is accurate enough and green when it is. |
| **From a log** | Pick a log in which the aircraft marked the two points itself (a spare switch flicked on the pilot position and again towards the centre, or the aircraft left standing still at each for 5 seconds). The aircraft's GPS gives the positions. |
| **Manual** | Type the pilot position (latitude, longitude, and the height if you know it) and either a point on the centre line or the heading from the pilot to the centre, or place the box on a map by dragging it into position and turning it. |

### How accurate the marks need to be { #accuracy }

The box faces from the pilot position towards the second mark, so the direction is only as good as the two positions and the distance between them. **Walk it asks for 2 m or better at each mark.** The size of the error in the direction, with the position out by the same amount at each mark in opposite directions (the worst case):

| Accuracy at each mark | Marks 30 m apart | 60 m apart | 100 m apart |
|---|---|---|---|
| 1 m | 3.8° | 1.9° | 1.1° |
| 2 m | 7.6° | 3.8° | 2.3° |
| 3 m | 11.4° | 5.7° | 3.4° |
| 5 m | 18.9° | 9.5° | 5.7° |

A phone often shows 3 to 5 m, which can put the box nearly 20° out over 30 m: too much to judge a flight against. In practice the errors at the two marks are largely the same (the atmosphere moves a GPS position the same way at both places, a short walk apart), and that part cancels in the direction, so the real error is smaller than the table. 2 m is a working figure that keeps even the worst case under about 8° over 30 m, and a longer walk shrinks it further: walk 50 m or more where you can. Once both marks are made the app shows the likely error in the box direction.

For the best position from a phone:

- Wait. The accuracy shrinks over the first half minute as the phone finds more satellites.
- Hold the phone flat, away from your body.
- Stand still.

Marking uses the position the phone has already settled on: if it reads 2 m or better when you press **Mark**, that position is taken at once.

### If the phone cannot reach 2 m { #better-gps }

- **Plug in a flight controller.** If a flight controller is connected to the phone's USB port, the app connects to it by itself and uses its GPS instead of the phone's. A flight controller's GPS is more accurate, and it reports its own accuracy.
- **Use From a log.** The aircraft's own GPS marks the points. Mark the pilot position and the centre with the aircraft before the flight, then pick that flight's log. It is the most accurate way, and the same log can be scored.
- **Manual.** If you already know the coordinates, for example from a map or a surveyed site, type them in.
