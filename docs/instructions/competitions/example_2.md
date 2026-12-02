# Example 2 - An In-Person Competition with Preliminary and Final Stages

This competition will run as follows:

- It starts with a Preliminary stage:
    - All competitors will fly three rounds of the preliminary schedule.
    - Each round will be normalised to 1000, based on the best raw-score in the round.
    - The best two rounds will count to the Preliminary stage result.
    - The Preliminary stage result will be normalised to 1000 based on the best stage score.
- The top five competitors will then progress to Final stage.
    - The result from the preliminary stage will be included as the first round.
    - The Final competitors will fly two rounds of the final schedule.
    - Each flown round will be normalised to 1000, based on the best raw-score in the round.
    - The best two of the three scores will count to the final result.

Most of the steps to create and run the competition are the same as Example 1, but with more use of the features of FCScore competitions. We will focus on the differences.

In FCScore, the competition will look like this:

![Figure 30](figure30.png)

## Create the Competition

Follow the same process as example 1, with the following settings:

- Enter the competition **Name**, for example "The Competition".
- Choose the **Organisation** (F3A) and, as the **Schedule** of the first round, the preliminary schedule (P25).
- Leave **Allow pilots to enter** and **Allow pilots to link their own flights** unticked, and leave the competition's **Normalisation** as **Raw Score**.

## Create the Preliminary Stage

The new competition already has a stage called Stage 1. Click the competition's title and, under the stage heading, select **Edit** to set it up as the preliminary stage. Give it the name PRELIMINARY, with the following features:

- The stage results are normalised to 1000; for this we set the normalisation to **Best Score**.
- Only the best two rounds for each competitor shall count to the stage result. For this we set **Use top n** to 2.
- Only the top five pilots will progress at the end of this stage. For this we use the **Progress top n** feature and set it to 5.

The resulting stage configuration is:

![Figure 32](figure32.png)

Click **Save**.

## Create the Preliminary Rounds

The stage already has Round 1, with the P25 schedule and its best flight normalised to 1000. Add Rounds 2 and 3 as for example 1, using the stage's **Add New Round**. The flights in each round are P25 schedule and the rounds have their best flight normalised to 1000. For each of the three rounds, the configuration is:

![Figure 33](figure33.png)

## Create the Final Stage

Click the competition's title and, under the competition heading, select **Add New Stage**.

The final stage has the following features:

- It has three rounds; two flown F25 rounds and one round containing the scores from the Preliminary Stage.
- A new stage starts with its result normalised to the best score. In this example we use the raw scores, so we set **Normalisation** to **Raw Score**.
- For the competitors progressing to this stage, the scores from the Preliminary Stage are not accumulated into the result (instead, they are included as the first round). For this, we select **Restart scoring from this stage**.
- Only the best two rounds count towards the result, so we use the **Use top n** feature set to 2.

The stage configuration is:

![Figure 34](figure34.png)

A new stage has no rounds, so add its three rounds next. Click the stage's heading and select **Add New Round**.

## Create the Final Rounds

### Round 1

This round is not a flown round, instead it contains the scores from the Preliminary Stage. For this, we use the **Score from previous stage** feature, selecting the Preliminary Stage in **Select Stage**. We leave **Normalisation** as **Raw Score**, so that the scores are copied unchanged:

![Figure 35](figure35.png)

### Rounds 2 and 3

These rounds are flown F25 rounds, with normalisation to 1000. Their configuration is:

![Figure 36](figure36.png)

## Add Competitors and Run the Competition

This follows the same steps as Example 1. Add the competitors with **Add pilot** and open and close each flown round from its heading. The completed competition is shown below.

![Figure 37](figure37.png)
