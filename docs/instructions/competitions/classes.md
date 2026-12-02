# Competitions with Several Classes

Many contests have more than one class, for example Sportsman, Advanced and Unlimited. In FC Score this is one competition with several classes.

- Each class has its own pilots, stages, rounds, results and directors.
- The competition has one name, one set of dates, one location and web page, and one information page. Public results and entries are set once for the whole competition. Entries have a fee for each class.
- A competition with a single class looks like one competition. Its page has no class headings until you add a second class.

## Creating a Competition

Choose **Create competition** on the competitions list (**Database** menu, **Competitions**). The button is shown to competition directors and administrators.

- Enter the **Name** of the competition.
- Optionally add a **Description**, a **Start Date** and an **End Date**.
- Optionally enter the **Location** and the **Web page** of the contest.
- Tick **Public results** if anyone should be able to see the results without logging in. See [The Information Page and Public Results](info_page.md).
- Choose the **Organisation** of the class (for example F3A or IMAC).
- Optionally choose the **Schedule** for the first round. The default, **Schedule (choose later)**, leaves it for you to set later.
- For a competition with more than one class, click **More than one class**. Each class then has a row where you give the class name (for example "Advanced"), its organisation and its schedule. Click **Another class** to add a row, and the cross at the end of a row to remove it. The competition name stays as you entered it above.
- The **Settings** box (called **Shared by all classes** when there are several) shows the FA Version and the choices **Allow pilots to enter** and **Allow pilots to link their own flights**, and the **Normalisation** of the final results. See the [Cheat Sheet](cheat_sheet.md).
- Click **Create**.

Every new class starts with a stage called Stage 1 and a round called Round 1, so you can start flying without setting up stages first. The round uses the schedule you chose. Change the names, add rounds and add stages from the menus described in [Example 1](example_1.md).

## The Page of a Competition with Several Classes

The page shows the name, dates, location, web page and description of the competition, then one table per class, one below the other. Above each table is the class's organisation, its number of pilots and its directors.

The competition directors also have these buttons at the top:

- **Edit details** opens **Edit competition**, where you change the name, description, dates, location, web page, **Public results** and the competition directors. Each class also has its own directors, set in the class's own settings.
- **Classes** opens the Classes popup, described below.
- **All classes** opens a menu of actions that work on several classes at once, described below.

The **PDF** button prints the results or the running order, with one class to a page. See [The Information Page and Public Results](info_page.md).

If the classes are scored at different analysis versions, the page warns you.

Each class's table has its own menu, on the class's title. It works like the competition menu in [Example 1](example_1.md). **Add pilot** at the bottom of a class's table adds a competitor to that class.

## The Classes Popup

Choose **Classes** to arrange the classes. A competition with a single class has the **Classes** button next to its title, so this is also how you add the second class.

### Adding a class

- Under **Add a class**, enter the **New class name** and choose its organisation and schedule, then click **Add class**.
- If the competition has only one class so far, first give that class a name in **Name the class you have now**.
- The new class takes the FA version, rules, dates and description of the first class, and the directors of the competition. It starts with Stage 1 and Round 1, like any new class.

### Renaming and reordering

- Change the name in the class's box and click **Rename**.
- The up and down arrows move a class up or down. Pilots see the classes in this order.

### Taking a class out

**Take out** makes a class into a separate competition. FC Score asks you to confirm, and tells you the new competition's name. The class keeps its pilots, stages, rounds and results. You cannot take out the only class.

### Joining other competitions

Under **Join other competitions into this one, as more classes**, tick the other competitions that you direct. FC Score then asks for:

- the **Competition name** for the combined competition, and
- a name for each class.

Click **Join**. Each class keeps its own directors, pilots and results. The directors of any of the joined competitions become directors of the whole competition.

## Actions Across Classes

The **All classes** menu saves repeating the same step in each class. Each action lists your classes with a tick box, shows what it would do to each class, and has a button at the bottom, such as **Open rounds (3)**. Untick a class to leave it out. After the action runs, each class shows whether it worked. If one failed, only the failed classes stay ticked, so you can try again. A class you do not direct is skipped.

| Action | What it does |
|--------|--------------|
| **Open rounds** and **Close rounds** | Opens or closes a round in each class. Check the round chosen for each class before you confirm. A round with no schedule is marked, because it accepts a flight of any schedule. |
| **Add a stage** | Adds a stage with the same settings to each class. |
| **Add a round** | Adds a round to a stage in each class. You choose the stage and the schedule for each class. The schedule suggested is the one of the previous round. |
| **Finalise a stage** | Finalises the stage with the number you choose in each class. No more flights can be added to a finalised stage. A stage that is open, or already finalised, is skipped. |
| **Copy stages and rounds** | Copies the stages and rounds of one class (names and rules) to classes that have none, or only an unused first round. Schedules are copied only between classes of the same organisation. |
| **Shared settings** | Changes the settings you tick in every class: description, start date, end date, who can enter and link flights, and the FA version. Setting the FA version to the current one can change the rankings. |
| **Class directors** | Adds a co-director to every class, or removes a director from every class. The directors of the competition as a whole are changed under **Edit details**. |

## How Pilots See Classes

- On the competitions list, a competition with several classes is one row. Click its name to see the classes.
- Where the competition takes entries, **Enter** opens the entry form, where the pilot chooses the classes. See [Entries](entries.md).
- Where it does not, and pilots may enter themselves, **Enter** asks which class to enter. A pilot may enter more than one class. A class that the CD adds pilots to says "The CD adds pilots".
- On the competition's page, the pilot sees one table per class.
