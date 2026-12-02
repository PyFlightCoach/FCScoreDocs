# The Information Page and Public Results

Every competition has an **Info** view next to **Results** and **Running Order**. It is the competition's own page: what it is, where and when, how to enter, and the documents pilots need. Competition directors (CDs) write it, and once it is published anyone can read it without logging in.

Information pages are being switched on in stages. If your client has no **Info** view, they are not available to you yet.

## What Visitors See

The **Info** view shows, from the top:

- the name, dates and location of the competition, its description and a photo;
- the short link of the page, with a button to copy it;
- **Entries**: whether entries are open, the fees, and the **Enter** button. See [Entries](entries.md);
- the About text written by the organiser;
- **Venue**: the name, the address, **Show on the map** and the directions;
- **Timetable**: a table of days, times and what happens;
- **Contact**;
- **Documents**: PDF and image files to open, with their sizes;
- **Entered**: who has entered, with their country and classes.

Parts that the organiser has left empty are not shown. If there is nothing at all, the page says "The organiser has not put more information here. See the results."

## Writing the Page (CDs)

On the **Info** view, a CD sees the buttons **Edit page**, **Entry settings** and **Entries**. Until the page is published, a note says that only the directors can see it. **Edit page** opens **Edit the information page**.

| Part | What to enter |
|------|---------------|
| **Publish this page** | The switch that makes the page public. See below. |
| **Short link** | A short, readable name for the address, such as `nationals-2027`. Use 3 to 64 lowercase letters, digits and hyphens. A few words that FC Score uses itself are refused, and so is a link that another competition already has. The button beside it copies the link. |
| **Photo** | Shown at the top of the page. Choose a JPEG, PNG or WebP file of up to 10 MB. The photo is saved as soon as you choose it. **Remove photo** takes it off. |
| **About (Markdown)** | Text about the competition, who can enter, local rules and so on. Use headings, lists, tables, links and https images. The **Preview** tab shows how it will look; **Write** goes back. Scripts, styles and other HTML are removed. |
| **Venue** | The venue's name, its address and the directions. For the map, fill in **Map location**. |
| **Timetable** | Click **Add a line** for each item. Give it a day, a time and what happens. The new line starts on the previous line's day, an hour later. The arrows reorder the lines and the cross removes one. |
| **Contact** | How to reach the organiser. |
| **Documents** | Under **Documents**, choose a PDF, PNG or JPEG file of up to 10 MB, give it a name, and click **Upload**. You can have up to 20. You can rename, reorder and remove documents. |

Click **Save the page** to save the text parts. Documents and the photo are saved at once, so you do not need to click **Save the page** for them.

### The map location

Paste the position of the venue into **Map location**, in either form:

- coordinates, such as `51.5074, -0.1278`, or
- a Google Maps address.

In Google Maps, right-click the place and click the numbers that appear to copy them, then paste them here. A short link from Google Maps (starting `maps.app.goo.gl`) cannot be read. Open it, then copy the numbers or the long address instead.

**Check on map** opens the position in Google Maps so you can see it is right. If you have not entered a position yet, **Find on map** searches Google Maps for the venue's name and address, so you can copy the numbers from there.

## Publishing

Tick **Publish this page** and save. From then on, the page, its documents, the entry form and the list of who has entered can be seen by anyone, without logging in. Until then only the directors can see them.

A visitor who is not logged in and finds a published page for a competition without public results sees only the **Info** view.

Untick **Publish this page** to withdraw the page. A short link stops working when the page is withdrawn or the link is changed.

## Addresses and Short Links

A competition's views have addresses that you can share:

| View | Address |
|------|---------|
| **Info** | `/competition/nationals-2027/` |
| **Results** | `/competition/nationals-2027/results/` |
| **Running Order** | `/competition/nationals-2027/running-order/` |

Put your site's address in front, and replace `nationals-2027` with your short link. If you have not made a short link, the competition's own number works in its place. Once the page is published with a short link, an address with the number moves to the short link.

Links to competitions that you saved before these addresses existed still open the competition.

## Public Results

By default only logged-in users can see a competition's results. Tick **Public results** and anyone can see the results tables, with the competitors' names, without logging in. Viewing a flight still needs a login: a score leads a visitor to the login page.

- Set **Public results** when you create the competition, or later in its settings: **Edit** on the competition's title menu, or **Edit details** for a competition with several classes. It covers every class.
- A logged-out visitor sees only public competitions on the competitions list, with a note saying so.
- A logged-in visitor sees **Public results** under the title of a public competition.
- The names of the competitors and of the directors are public. Think about this before you tick the box.
- A round with **Hide Results** ticked shows its scores as ***.** and lists the pilots in flying order, until you release the results. The pilot who flew the round can still see their own score.

**Public results** and **Publish this page** are separate choices. The first shows the tables, the second the **Info** view.

## Printing the Results (PDF)

The **PDF** button on **Results** and **Running Order** opens your browser's print window. Choose **Save as PDF** there, or print on paper.

- The sheet is black on white, with one class to a page.
- It shows the competition's name, location and dates, the class's organisation, number of pilots and directors, and the table.
- The heading of a results sheet says **Provisional results**, or **Final results** once every stage of the class is finalised. To finalise a stage, close its rounds, then choose **Finalise** on the stage's menu. In a competition with several classes, **All classes**, **Finalise a stage** does it in every class at once. See [Competitions with Several Classes](classes.md).
- A results sheet ends with two signature lines, **Contest director** and **Posted at**.
- The running order sheet is headed Running order and has no signature lines.
