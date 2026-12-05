# Breaks and Unfinished Sequences

A sequence is not always flown straight through. It may be interrupted, a figure may be flown again or left out, or the model may have to land and finish the sequence in another flight. FCScore can record each of these when you [split the manoeuvres yourself](manoeuvre_segmentation.md#manual). Automatic splitting does not find breaks.

## Recording a break

1. Split the manoeuvres as usual up to the break.
2. Press `b` to change the current manoeuvre to a **break**, and click the ribbon where judging starts again.
3. Complete the break card:
    - **Kind of break**: Interruption, Inserted figure, Correction, Landing or Reflight.
    - **Cause**: Pilot, Safety, Weather, Traffic, Equipment or Director's request.
    - **Judging resumes with**: the next figure to be judged. Any figures skipped score 0.
    - **Penalty (points off the total)**: filled in with the proposal from the rules. You can change it.
4. Carry on splitting.

On the results page each break is listed between the figures. Before you upload you can change its **cause** and **penalty** there: choosing Safety, for example, removes a proposed penalty.

The uploader, or the competition director, decides how a break is treated. FCScore only proposes. A penalty is meant for a break caused by flying a manoeuvre incorrectly, so none is proposed for a safety break.

Where the rules judge the figure after a break as the first of a sequence, and the figure before it as the last, FCScore scores their entry and exit lines that way.

## What the rules propose

| Rules | Proposal |
| --- | --- |
| IMAC | Interruption or correction: 10 (Basic), 20 (Sportsman), 40 (Intermediate), 70 (Advanced), 100 (Unlimited). The interrupted figure scores 0. No penalty for safety, weather, traffic, equipment or the director's request. |
| IAC | Interruption or correction: 5 (Primary), 10 (Sportsman), 25 (Intermediate), 50 (Advanced), 100 (Unlimited). One weather break is free. No penalty for safety, traffic, equipment or the director's request. The rules themselves penalise a break for the competitor's own safety of flight; record it with the cause Pilot if that is the ruling. |
| IAC Glider | As IAC, with 5 (Primary and Sportsman), 15 (Intermediate), 30 (Advanced), 70 (Unlimited). |
| CIVA | Interruption, inserted figure or correction: 50 (Intermediate), 80 (Advanced), 100 (Unlimited). One weather break is free. No penalty for safety, traffic, equipment or the director's request. |
| CIVA Glider | Interruptions are not allowed. An inserted figure carries 70. |
| F3A | There is no break procedure and no penalty. A figure not completed scores 0. |

## Flying only part of a sequence

You can upload a flight that stops before the last figure. Place **Landing** after the last figure you flew and choose what happens to the rest:

- **Unfinished: the rest can be flown in another flight** (the choice unless you change it). Choose the figure the next flight starts with and why the flight ended.
- **The sequence ends here**: the remaining figures score 0.

The same choice is offered on the upload menu, also if you have not placed a Landing yet.

To remove figures you have already split, open the menu beside a manoeuvre and choose **Delete this and the later splits**, or change that manoeuvre to **Landing**.

## Continuing in another flight

Upload the first part as an unfinished sequence. It is stored as **incomplete**: it cannot be entered in a competition and it does not count on leaderboards or records until it is continued or finished.

Open the stored flight and, under the flight information, choose:

- **Continue with another log** to load the BIN of the next flight. Split it from its take-off, starting at the first figure still to be flown, then upload. The new recording is added to the stored sequence, which keeps its comment, privacy and wind.
- **Finish without continuing** to score the remaining figures 0. The sequence cannot be continued afterwards.

Only the pilot or contributor can continue or finish a sequence. A continuation needs an ArduPilot BIN.

## Changing the breaks of a stored flight

Choose **Show breaks** under the flight information to see the breaks and the figures not flown. The pilot or contributor can change the cause and penalty and **Save breaks**. For a competition flight the competition director decides. The total is worked out again.

## Limits

- A sequence flown over more than one recording cannot be split again after it is stored.
- The kind of a break cannot be changed on a stored flight.
