# Example 1: A Typical 1-Day, 3-Round, In-Person Competition

This competition will run as follows:

- All competitors will fly three rounds of the same schedule.
- Each round will be normalised to 1000, based on the best raw-score in the round.
- The best two rounds for each competitor will count to the competition result.

In FCScore, the competition will look like this:

![Figure 1](figure1.png)

## Create the Competition

- On the menu ribbon, open the **Database** menu and choose **Competitions**.
- Click **Create competition**. This button is shown to competition directors.
- A pop-up appears to create the competition.
- Enter the competition **Name**.
- Optionally add a **Description**, and enter the planned **Start Date** and **End Date**. You can also enter the **Location** and **Web page** of the contest.
- Choose the **Organisation** from the pulldown (for example F3A) and the **Schedule** for the first round.
- For this example, we do not want competitors to enter themselves, so leave **Allow pilots to enter** and **Allow pilots to link their own flights** unticked. We only need normalisation for the rounds, so leave the competition's **Normalisation** as **Raw Score**.
- Click the **Create** button.

Your new competition is shown. It already has a stage, Stage 1, and a round, Round 1, so you can start flying without more set-up. Because it has only one stage, the table shows no row for the stage, and the stage's menu is on the competition's title.

## Set Up the Stage

- Click the competition's title to open its menu. It has a heading for the competition and one for **Stage: Stage 1**.
- Under the stage heading, select **Edit**.
- This brings up the stage pop-up.
- Only the best two-from-three rounds count, so we add the **Use top n** rule with a value of 2.
- Stage 1 starts with its result normalised to the best score. Here we want the stage total to be the sum of the two best rounds, so change **Normalisation** to **Raw Score**.

![Figure 6](figure6.png)

- Click the **Save** button.

## Set Up the Rounds

- Click the title of the competition and, under the stage heading, select **Add New Round**.

![Figure 8](figure8.png)

- This brings up the New Round pop-up.
- Choose the **Schedule** for the round.
- For this example, we want the best raw-score normalised to 1000. This is the default: **Best Score** in the **Normalisation** pull-down, with 1000 in the **Normalise to** box.

![Figure 9](figure9.png)

- Click the **Create** button. This adds Round 2.
- Repeat the above to add Round 3.
- Round 1 was added for you. If you left its schedule to be chosen later, click its heading and select **Edit** to choose it.

Your competition now has three rounds:

![Figure 10](figure10.png)

## Add the Competitors

- At the bottom left of your competition, click the **Add pilot** button. This will bring up the User Search pop-up.

![Figure 11](figure11.png)

- Enter the name or email address of the FCScore user and click **Search**.

![Figure 12](figure12.png)

- FCScore users who match the search (if any) will be shown in the search results:

![Figure 13](figure13.png)

- If your competitor is already an FCScore User, click on them in the search results and then click **Add**.
- If your competitor is not an FCScore User, click on **Can't find your user? Create a new one here** to bring up the new user pop-up.

![Figure 14](figure14.png)

- Enter the competitors name and select their country.
- It is preferable to enter their email address - this will allow them to claim the account as their own (including their flights) in the future.
- When you have entered an email address, **Send them an email suggesting they sign up** is ticked. Untick it if you do not want the email to be sent.
- Click **Create and Add**.
- Repeat for all of your competitors.

Your competition now has competitors. In this example, I have added ten competitors:

![Figure 15](figure15.png)

## Changing the Running Order

- In the top navigation bar, click **Running Order** to see the order in which the competitors fly. To begin, each competitor has the same default running order in each round:

![Figure 16](figure16.png)

- Click the competition's title and, under the stage heading, select **Running Order**.

![Figure 17](figure17.png)

- Since there are ten competitors, we rotate the running order by three competitors each round. Set **Rotate by** to 3.
- Click **Apply**.

![Figure 18](figure18.png)

The running order is updated:

![Figure 19](figure19.png)

Click **Results** in the top navigation bar to go back to the results.

## Run the Competition

### Start Round 1

- Click on Round 1 to bring up the Round menu.
- Select **Open**.

![Figure 20](figure20.png)

The colouring will change to show that the round is open:

![Figure 21](figure21.png)

If the round has no schedule, FC Score first tells you that a flight of any schedule can be added to it. Click **Open anyway**, or cancel and choose a schedule with **Edit**.

### Upload a Flight

- Create and score the flight as you would normally.
- Before uploading, select the **Link to competition** checkbox.

![Figure 22](figure22.png)

- Click the **Select Competition** button. A pop-up appears with the competitions you can upload to. Click **Select** on the correct competition:

![Figure 23](figure23.png)

- You can now select the **Round** and the **Pilot** for the flight, and click **Upload**.

![Figure 24](figure24.png)

- The flight is uploaded. Click **Competition** in the message that appears to see the competition's results, updated with the flight:

![Figure 25](figure25.png)

### Assign an Already Uploaded Flight

If you or a competitor has already uploaded a flight to the database, you can directly add it to the competition for that competitor for a round.

- Click on the **...** for the competitor and round you want to assign a flight for. Select **Link Flight from DB**.

![Figure 26](figure26.png)

- A list of flights is shown for the competitor. Click **Link** for the desired flight.

![Figure 27](figure27.png)

- The flight is added to the competition.

### Close the Round

Once you have added flights for the competitors, you should close the round.

- Click on the Round heading and click **Close** in the pop-up.

![Figure 28](figure28.png)

### Finish your Competition

Once all of the flights are flown and uploaded, your competition is complete. FCScore automatically applies the competition rules you have configured, such as normalisation and dropping rounds.

When the results are settled, click the competition's title and, under the stage heading, choose **Finalise**. No more flights can then be added, and the printed results say **Final results** instead of **Provisional results**.

![Figure 29](figure29.png)

Click **PDF** to print the results, or save them as a PDF, for the contest notice board. See [The Information Page and Public Results](info_page.md). If you want people outside FC Score to see the results, tick **Public results** in the competition's settings.
