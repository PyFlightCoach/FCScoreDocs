# Cheat Sheet

## Competition Options

These are set when you create a competition, and later in its settings (**Edit** on the competition's title menu, or **Edit details** for a competition with several classes).

| Option | Description |
|--------------------|-------------|
| **Name** | The name of the competition. |
| **Description** | Text shown under the name on the competition's page. |
| **Start Date** and **End Date** | These are planning dates. The actual dates and times in the database are calculated from when you open and close rounds. |
| **Location** | Where the competition is. Shown under the name. |
| **Web page** | The competition's web address. Shown as a link under the name. |
| **Public results** | Anyone can see the results tables, with the competitors' names, without logging in. Viewing a flight still needs a login. See [The Information Page and Public Results](info_page.md). |
| **Organisation** | The organisation (for example F3A or IMAC) a class belongs to. It decides which schedules the class's rounds can use. |
| **Schedule** (when creating) | The schedule of the first round. **Schedule (choose later)** leaves the round without one. |
| **More than one class** and **Another class** | Create the competition with several classes. See [Competitions with Several Classes](classes.md). |
| **Allow pilots to enter** | Allows pilots to add themselves to the competition. Otherwise, only CDs can add competitors. Where a competition takes entries, pilots enter through the entry form instead. |
| **Allow pilots to link their own flights** | Allows pilots to upload-and-link or link their own flights. Otherwise, only CDs can link flights. |
| **FA Version** | The analysis version the competition is scored at. A competition at an old version cannot take new flights until you set it to the current version, which can change the rankings. |
| **Contest Directors** or **Class Directors** | The CDs of the competition, or of a class of a competition with several classes. **Add Director** adds one, **Remove** removes one. |
| **Normalisation** | See below. |

## Menus

Click the title of a competition, a stage or a round to open its menu. With a single stage, the stage's menu is on the competition's title too, under its own heading. Only CDs see all of these.

| Menu | Items |
|------|-------|
| Competition | **Edit** (**Info** for pilots), **Add New Stage**, **Attributes**, **Delete** |
| Stage | **Edit**, **Add New Round**, **Running Order**, **Finalise** or **Unfinalise**, **Attributes**, **Delete** |
| Round | **Edit**, **Open** or **Close**, **Attributes**, **Delete** |

A round with no schedule accepts a flight of any schedule. When you choose **Open** for such a round, FC Score asks first. Choose **Open anyway**, or cancel and use **Edit** to choose a schedule.

**Finalise** stops any more flights being added to the stage, and the stage cannot be changed until you choose **Unfinalise**. It is not offered while one of the stage's rounds is open. A class's printed results say **Final results** once every stage is finalised.

## Stage Options

| Option | Description |
|--------------------|-------------|
| **Name** | The name of the stage. |
| **Normalisation** and **Normalise to** | See below. Applies to the result of the stage. |
| **Progress top n** | Only the best N competitors will be progressed from this stage to the next stage. |
| **Use top n** | For each competitor, their best N round scores count (other scores are “dropped”). |
| **Restart scoring from this stage** | For competitors in this stage, all previous stage scores are dropped. An example is a FINAL stage where, for those making the FINAL, only the scores from the FINAL decide the result. |

## Flight Rules

Flight rules are set on a stage and apply to all of its rounds.

| Option | Description |
|--------------------|-------------|
| **Must boot whilst round is open** | Flights will only be accepted if their log file start time is from when the round is open. |
| **Must upload whilst round is open** | Flights will only be accepted if they are linked when the round is open. |
| **upload within (hours from boot)** | Flight will only be accepted if it is uploaded and linked within N hours of the log file start time. |
| **Prevent flight overwrite** | Competitors may only link one flight to a round. If they subsequently try to link another (probably better!) flight, it will be rejected. Only a CD can overwrite a flight. |

## Round Options

| Option | Description |
|--------------------|-------------|
| **Name** | The name of the round. |
| **Schedule** | The schedule the flights in the round fly. A round without one shows **No schedule yet**. |
| **Normalisation** and **Normalise to** | See below. Applies to the scores of the round. |
| **Score from previous stage** | Takes the scores from a previous stage, chosen in **Select Stage**, and uses them as the Raw Scores in this round. |
| **Hide Results** | Hides the scores and flights of this round until its results are released. Hidden scores show as ***.**. |

## Normalisation Options (Applies to Competition, Stages and Rounds)

| Option | Description |
|--------------------|-------------|
| **Raw Score** | No normalisation is applied; the raw flight scores are used. |
| **Best Score** | Normalisation is applied such that the best score is normalised to **Normalise to**. |
| **Average Score** | Normalisation is applied such that a raw score equal to the average of all scores would be normalised to **Normalise to**. |

## Running Order Rotation Options

Choose **Running Order** on a stage's menu, set the options and click **Apply**.

| Option | Description |
|--------------------|-------------|
| **Continue from previous stage** | The first round of this stage will be taken from the last round of the previous stage (with rotation applied). |
| **Randomise first round** | The first round of this stage will have a random running order applied. Not offered when continuing from the previous stage. |
| **Rotate by** | The running order will be shifted down by this many pilots between rounds. A negative number shifts it up. |

## Classes

See [Competitions with Several Classes](classes.md) for how these work.

| Option | Description |
|--------------------|-------------|
| **Classes** | Opens the Classes popup: **Add class**, **Rename**, move up and down, **Take out**, and **Join**. |
| **Edit details** | Changes the name, description, dates, location, web page, **Public results** and directors of a competition with several classes. |
| **All classes** | Actions across classes: **Open rounds**, **Close rounds**, **Add a stage**, **Add a round**, **Finalise a stage**, **Copy stages and rounds**, **Shared settings** and **Class directors**. |

## Information Page Options

These are in **Edit page** on the **Info** view. See [The Information Page and Public Results](info_page.md).

| Option | Description |
|--------------------|-------------|
| **Publish this page** | Anyone can see the page, its documents, the entry form and the list of who has entered, without logging in. Until then only the directors can. |
| **Short link** | A readable address for the competition, of 3 to 64 lowercase letters, digits and hyphens. |
| **Photo** | A JPEG, PNG or WebP photo of up to 10 MB, shown at the top. |
| **About (Markdown)** | The text of the page. |
| **Venue** | A name, an address, a **Map location** (coordinates or a Google Maps link) and **Directions**. |
| **Timetable** | Lines of day, time and what happens. |
| **Contact** | How to reach the organiser. |
| **Documents** | PDF, PNG or JPEG files of up to 10 MB each, up to 20 in all. |

## Entry Settings

These are in **Entry settings** on the **Info** view. See [Entries](entries.md).

| Option | Description |
|--------------------|-------------|
| **Closed** | Pilots cannot enter through FC Score. |
| **Free entry** | Entering costs nothing. |
| **Pay the organiser directly (offline)** | Pilots enter here and pay you in the way you describe. You mark entries as paid. |
| **Pay online with Stripe** | Pilots pay by card, into your own payment account. Only where online payment is available. |
| **Entries open** and **Entries close** | When entries start and stop. |
| **Currency** | A three letter code, such as GBP. |
| **Fees** | For each class: whether it is offered, its **Fee** and its **Places**. |
| **Pilots may enter more than one class** | Lets a pilot enter several classes. |
| **A pilot in several classes pays** | **The fee of each class**, or **One fee: the highest of the classes entered**. |
| **Most entries, all classes together** | The most entries the competition takes. Directors can enter pilots beyond it. |
| **A pilot in several classes counts as** | **One entry for each class**, or **One entry in all**. |
| **Who may enter** | Countries whose pilots may enter. None chosen means any country. Directors can enter anyone. |
| **Extras** | Things to buy with an entry, such as a practice day. Each has a name, description, **Price**, **Most each** and **Capacity**. |
| **Questions for entrants** | Questions of kind **Text**, **Number**, **Choice**, **Yes / no** or **Date**, which can be **Required**. |
| **Discounts** | A name and a percentage off the class fees, who may have it, and optionally **Needs a code from you**. |
| **How to pay you** | Instructions for **Pay the organiser directly (offline)**. |
| **Refund policy** | What a pilot who withdraws can expect. |
| **Stripe account** | The account to pay into, for **Pay online with Stripe**. |
| **What FC Score gets** | See below. |

## What FC Score Gets (Contribution)

| Option | Description |
|--------------------|-------------|
| **Nothing** | The competition gives nothing to FC Score. |
| **A percentage of each online entry fee** | A share of each class fee paid online, after any discount, of up to 50%. |
| **A fixed amount for the whole competition** | Taken from online class fees until the amount is reached. If they are not enough, FC Score receives less. |

For all of them: it is taken from class fees only, never from extras. FC Score never takes more than half of the class fees. It is given back in proportion when a payment is refunded. The pilot pays nothing extra. The choice is public. See [Payments](payments.md).
