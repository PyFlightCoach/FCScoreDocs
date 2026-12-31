# How a Score is Made

FCScore judges a flight from the log of a small recorder in the aircraft. It scores F3A, IMAC, IAC and CIVA, and follows the rule book of your discipline. The same log, split into the same manoeuvres and with the same box, always gives the same score. This page is the short version, about five minutes, for anyone who wants to discuss how a fault should be marked.

## The average of 100 judges

Imagine 100 very competent, honest human judges. They all know the rules very well, but they are human, so they won't all notice every error. FCScore tries to give the average of that group.

- An error worth 1 point that is hard to see might be noticed by 10 of the 100 judges. FCScore takes off 0.1 points.
- An error worth 1 point that is easy to see might be noticed by 90 of them. FCScore takes off 0.9 points.

## From the log to the elements

The log says where the aircraft was and which way it pointed, many times a second.

1. The flight is split into **manoeuvres**, using the sequence you said you would fly.
2. Each manoeuvre is split into **elements**: lines, loops, rolls, snaps, spins, stall turns and tail slides.

![A humpty bump, coloured by element: lines, parts of loops, a roll and a snap](how_a_score_is_made/elements.webp){ width="480" }
/// caption
A humpty bump with a roll on the way up and a snap on the way down, split into its elements.
///

Nobody can say to the metre where a line ends and a loop begins. FCScore makes an initial guess by comparing the flight with the manoeuvre it expects. An optimiser then starts from that guess and moves the splits to find the best score for the whole manoeuvre.

Keep that in mind when you compare two versions of a rule. The change may be in one loop, but the best splits can move as well, and then other faults in the manoeuvre change a little too.

## Points only come off

Every manoeuvre starts at 10. Each fault takes something off, and what is left is the mark. It can't go below zero. The mark is then multiplied by the manoeuvre's difficulty, its K factor.

The points taken off are called **downgrades**, and there are three kinds:

- **Intra:** how the elements are flown, such as a line that drifts, a loop that isn't round or a roll that stops short.
- **Inter:** how the elements compare with each other, such as two loops of different sizes, or lines of different lengths on either side of a roll.
- **Box:** a manoeuvre that is off centre or outside the box. In F3A these come off the manoeuvre. In IMAC, IAC and CIVA they normally count in one separate mark for the whole sequence.

Many intra downgrades run across several neighbouring elements:

- A line with a roll in it is split into a line, a roll and a line, but its drift is charged as if it were one line. An error that is already there is not charged again after a split.
- The roundness of a loop is judged over all its parts that share the same centre, even when there are rolls in it.

## An intra downgrade, step by step

The intra (within element) downgrades are worked out in four steps. Take a level line that slowly starts to sink, until the aircraft is flying 10 degrees below the direction it should.

1. **Measure.** How big is the error at each moment? Here it grows from 0 to 10 degrees. What is measured follows the rule book. F3A and IMAC judge the flight path of a line. IAC and CIVA judge the flight path for climbing or sinking on a level line, but on vertical and 45 degree lines they judge where the aircraft points.
2. **What can a judge see?** Judges are human, so not all of them would notice every error. FCScore estimates what share of good judges would notice this one, and reduces the error to match (see [the average of 100 judges](#the-average-of-100-judges)). We call this the **visibility**. A judge has to do two things, and each can be easy or hard.

    The first is to **picture the correct manoeuvre**, because nothing in the sky shows it:

    - **The angle of the line.** Horizontal and vertical lines are easy to picture. 45 degree lines are harder.
    - **The angle of the wings.** Wings level, knife edge and inverted are easy to picture. Angles in between are harder.

    The second is to **see the error**:

    - **The direction of the error.** Drift across the judge's view is easy to see. Drift towards or away from the judge is hard to see.
    - **The attitude of the aircraft.** In a roll the wing tips move up and down. That is easiest to see when the aircraft is side-on, and hardest when the judge is looking at its top or bottom.
    - **The position in the box.** Errors are harder to see when the aircraft is high, or far to one side.
    - **The view of a loop.** Its shape is easiest to see face-on, and a full loop shows more than a quarter of one.

    The bigger the error, the more judges notice it, however hard it is to see. A drift of 90 degrees or more counts in full wherever it is.

3. **Which part counts?** Some rules look at the whole stretch, whether that is one element or several, and others only at its end or at one moment. For drift on a line, only growth counts. A correction costs nothing. Drifting off again costs again.

4. **Points.** A price from the rule book turns the error into points. For drift it is about 1 point for every 15 degrees in F3A, 10 degrees in IMAC, and 5 degrees in IAC and CIVA.

Here is step 3 on a line that sinks, is corrected, and sinks again.

![A line in three parts: an error that costs points, a correction that is free, and another error that costs points](how_a_score_is_made/which-part-counts.webp){ width="480" }
/// caption
Red costs points and grey is free. The dashed line is the correct one.
///

Even with a good view, not every judge notices a small drift, so it costs less than the full price. Flown low and straight in front of the judge, the line that sinks by 10 degrees once costs about:

| Discipline | Points |
| --- | --- |
| F3A | 0.3 |
| IMAC | 0.4 |
| IAC and CIVA | 0.9 |

The direction of the error matters too. Here a line is off by 10 degrees at the end, once downwards and once away from the judge.

![Two views from the judge's place: a line that sinks is easy to see, one that drifts away is hard to see](how_a_score_is_made/what-a-judge-sees.webp){ width="480" }
/// caption
Both lines seen from the judge's place, with the correct line dashed. In IMAC the first costs about 0.4 points and the second about 0.2.
///

!!! note
    Inter downgrades work differently. FCScore works out how different the two elements are, such as one loop 10% larger than the other. Small elements cost less, because the difference is harder to see.

    In F3A and IMAC the points for drift are also adjusted for how long the manoeuvre takes, so that a large manoeuvre isn't marked down only for its size. That is left out of these examples.

## Where the rules come from

The rule book is written for people. It often says what is wrong without giving a number a computer can use. So there are two kinds of rule:

- **Straight from the rule book,** such as 1 point for 5 degrees in IAC and CIVA, or for 15 degrees in F3A.
- **Our approximation,** where the book gives no number. How round is round enough? How much of a wing drop can a judge see at 150 metres?

![A flown loop drawn over the circle nearest to it](how_a_score_is_made/round-loop.webp){ width="480" }
/// caption
Three quarters of a loop with rolls in it. It is split into four elements, but its roundness is judged as one loop. FCScore finds the circle it is most like, and measures how far the loop wanders from it. How much that should cost is our approximation.
///

The second kind is where the opinion of judges and pilots helps most. The [downgrade reference](../downgrades/index.md) says for each downgrade what it measures, and quotes the rule it is based on where there is one.

## What FCScore does not judge

- It marks what the log shows. Anything a log can't show, such as noise, isn't marked.
- It has no overall impression. A judge may feel that a manoeuvre was better than its faults. FCScore only adds up the faults.
- It depends on a good log. If the recorder is mounted crooked or the position is poor, the score suffers.

## Read more

- [Analysis Process](index.md), each step in detail
- [Every downgrade](../downgrades/index.md), by discipline
- [The judging game](../instructions/judging_game.md), to try your own eye against FCScore
