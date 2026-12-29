# How a Score is Made

FCScore judges a flight from the log of a small recorder in the aircraft. It follows the rule book of your class, and the same log always gives the same score. This page is the short version, about five minutes, for anyone who wants to discuss how a fault should be marked.

## From the log to the pieces

The log says where the aircraft was and which way it pointed, many times a second.

1. The flight is cut into **figures**, using the list of figures you said you would fly.
2. Each figure is cut into **elements**: lines, loops, rolls, snaps, spins and stall turns. A humpty bump, for example, is a quarter loop, a line up, a half loop, a line down and another quarter loop.

![A whole flight drawn as a ribbon, with one figure highlighted](how_a_score_is_made/flight.webp)
/// caption
A real F3A flight as the recorder saw it. The fifth of its 17 figures, the Triangle, is picked out.
///

![The Triangle, coloured by element: lines, parts of loops and rolls](how_a_score_is_made/elements.webp)
/// caption
The same Triangle, cut into lines, parts of loops and rolls.
///

Almost every fault belongs to one element, or to a comparison between two of them, so these cuts matter. Nobody can say to the metre where a line ends and a loop begins. FCScore tries many places to cut and keeps the ones that give the pilot the best score for the whole figure.

Keep that in mind when you compare two versions of a rule. The change may be in one loop, but the best cuts can move as well, and then other faults in the figure change a little too.

## Points only come off

Every figure starts at 10. Each fault takes something off, and what is left is the mark. The mark is then multiplied by the figure's difficulty, its K factor.

There are three kinds of fault:

- **Within an element:** a line that drifts, a loop that isn't round, a roll that stops short.
- **Between elements:** two loops of different sizes, or lines of different lengths on either side of a roll.
- **Position:** off centre, or outside the box. In F3A these come off the figure. In IAC, CIVA and IMAC they count in one separate mark for the whole sequence.

![Bars from 10 down to 6.98: 2.35 within elements, 0.25 between elements, 0.41 for position](how_a_score_is_made/points-come-off.webp)
/// caption
The mark of that Triangle, on the Hard setting. It loses most of its points to many small faults within its elements.
///

## One fault, step by step

Every kind of fault is called a **downgrade**, and each is worked out in four steps. Take a level line in F3A that slowly starts to sink, until the aircraft is 15 degrees below the direction it should fly in.

1. **Measure.** How far is the flight path from where it should point, at each moment? Here the error grows from 0 to 15 degrees.
2. **What can a judge see?** The judge sits in one place. Drift across the judge's view is easy to see, and drift towards or away from the judge is hard to see. Small errors that are hard to see are made smaller. Large errors count in full wherever they are.
3. **Which part counts?** Some rules look at the whole element, and others only at its end or at one moment. For drift on a line, only growth counts. Coming back to the right direction costs nothing.
4. **Points.** A price turns the error into points. In F3A, drift on a line costs 1 point for every 15 degrees that are left after step 2.

FCScore also scales small drift errors down by a fixed factor in step 2. So with a perfect view that line loses a little over half a point. If the view is only half as good, it loses about 0.3.

![A graph of the drift: 15 degrees measured, 6.4 degrees after allowing for the view, 0.43 points](how_a_score_is_made/four-steps.webp)
/// caption
The line flown 50 metres up, straight in front of the judge.
///

The direction of the drift matters too. Here the same line drifts by the same 15 degrees, once downwards and once away from the judge.

![Two views from the judge's place: a line that sinks loses 0.4 points, one that drifts away loses 0.2](how_a_score_is_made/what-a-judge-sees.webp)
/// caption
Both lines from the judge's place. The drift away is harder to see, so it costs less.
///

!!! note
    In F3A and IMAC the points for drift are also adjusted for how long the figure takes, so that a large figure isn't marked down only for its size. That is left out of this example.

## Where the rules come from

The rule book is written for people. It often says what is wrong without giving a number a computer can use. So there are two kinds of downgrade:

- **Straight from the rule book,** such as 1 point for 15 degrees.
- **Our approximation,** where the book gives no number. How round is round enough? How much of a wing drop can a judge see at 150 metres?

![A flown loop drawn over the circle nearest to it](how_a_score_is_made/round-loop.webp)
/// caption
No flown loop is perfectly round. FCScore finds the circle it is most like, and measures how far the loop wanders from it. How much that should cost is our approximation.
///

The second kind is where the opinion of judges and pilots helps most. The [downgrade reference](../downgrades/index.md) says for each downgrade what it measures, and quotes the rule it is based on.

## What FCScore does not judge

- It marks what the log shows. Anything a log can't show, such as noise, isn't marked.
- It has no overall impression. A judge may feel that a figure was better than its faults. FCScore only adds up the faults.
- It depends on a good log. If the recorder is mounted crooked or the position is poor, the score suffers.

## Read more

- [Analysis Process](index.md), each step in detail
- [Every downgrade](../downgrades/index.md), by class
- [The judging game](../instructions/judging_game.md), to try your own eye against FCScore
