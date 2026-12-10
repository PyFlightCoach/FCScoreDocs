# Privacy Notice

!!! warning "Draft for review"
    This page is a draft. The boxes marked **Review note** list things to decide or fix before it
    is published, and are removed then. Text in [square brackets] is to be filled in.

This notice explains what personal data Flight Coach Score (FC Score, at flightcoach.org) holds,
why, who can see it, how long it is kept and what you can ask for.

## Who Runs FC Score

FC Score is run by Flight Data Analytics Ltd, a company registered in [England and Wales] with
number [company number], whose registered office is at [registered office address] ("we"). We
decide how your data is used, and are responsible for it under UK data protection law.

!!! warning "Review note: who runs FC Score"
    - This assumes the company runs the whole of FC Score (option A of D9 in the FCScore
      subscription plan). If instead you keep FC Score and license the paid features to the
      company (option B), this section names you for the free service and the company for
      payments and subscriptions, and says which is responsible for what.
    - Donations through Ko-fi go to you personally, not to the company. If the site keeps its
      donation link, say so here, with a link to Ko-fi's privacy policy.

Contact for anything about your data: **thomasdavid0@gmail.com**.

## What We Hold, and Why

### Your account

When you register we ask for your first and last name, email address, country and a password. You
can add a photo and a short biography to your profile. We record when you joined and, roughly,
when you were last active.

- We use these to run your account, to show your name and country with your flights and results,
  and to email you about your account (verification, password reset, competition entries).
  This is needed to provide the service you signed up for.
- Your password is stored only in a scrambled form (a hash) that cannot be turned back into the
  password.
- If you link an AcroWRX account, we store its user id so flights sent from AcroWRX go to you.

### Pilots entered by someone else

A competition director, or a partner application such as AcroWRX, can create a pilot record for
someone who is not registered, with their name, country and, optionally, email address. The
person can later claim it by resetting the password. Directors who do this must have the pilot's
agreement (see the [Organiser Terms](organiser-terms.md)).

### Flights

When you upload a flight we store the log file you uploaded, the analysis worked out from it, the
scores, the date, the wind you entered, any comment and the position of the flying field (the
origin of the box). Log files can contain the aircraft's GPS track and other sensor data.

- We use these to score and show your flights, for leaderboards, records and competition results,
  and to improve the scoring.
- You choose how much of each flight others can see (see below).

### Competitions and results

If you fly in a competition on FC Score, your name, country, scores and placings appear in its
results. Directors can hide a round's results until they announce them; while hidden, the round's
flights are shown only to you, the directors and administrators.

### Competition entries

When you enter a competition through FC Score we store the classes and extras you chose, your
answers to the organiser's questions, any discount, the amounts due, paid and refunded, the
status of your entry and any note the organiser adds.

- The **organiser** (the competition's directors) sees your name, country, email address,
  answers and payment status, and can download them. The organiser uses them to run the
  competition and is responsible for what they do with them after that.
- Once the organiser publishes the competition's information page, the **entry list** (your name,
  country and classes) is public.
- We email you a confirmation when you are entered.

### Online payments

Entry fees paid online are taken by Stripe, a payment provider, on the organiser's own Stripe
account. You pay on Stripe's page. **We never see or store your card details.**

- We send Stripe your email address, the entry's number and a description such as "{competition}
  entry: {your name}", so that Stripe can send you a receipt and the organiser can match the
  payment.
- We store Stripe's reference numbers for the payment, the amounts, and whether it was refunded
  or disputed.
- Stripe uses your data under its own privacy policy: <https://stripe.com/privacy>.

### Organisers' payment accounts

A director who connects a Stripe account gives the organisation's name, country and website, and
we pass their FC Score email address to Stripe. Stripe collects identity and bank details
directly; we do not see them. We store the Stripe account's reference and whether it can take
payments.

### Usage statistics

To see how the site is used and to find faults, we count page views and visitors.

- Each open page sends a short message every 30 seconds saying which kind of page it is (for
  example "flight results", not the address or anything on it). If you are logged in,
  administrators can see your name against the page you are on while you are there.
- To count unique visitors we keep a scrambled code made from your IP address and a random value
  that changes every day, so a visitor cannot be followed from one day to the next. We do not
  store IP addresses for this.
- These counts are kept in memory only, for at most 14 days, and are lost when the site restarts.
- The analysis service records which features were used, and the flying field's position rounded
  to about 10 km. It does not record IP addresses.

### Server logs

Our web server records each request's IP address, time, address requested and result, to keep the
site secure and working. The database service logs requests with the account that made them.

### Cookies and storage in your browser

| Name | What it is for | How long |
|------|----------------|----------|
| `fcs_auth_…` | Keeps you logged in. | 30 days without use, 90 days at most. |
| `server` | Remembers which server the site uses. | Until you close the browser. |
| `fcscore_cookie_consent` | Remembers that you saw the cookie message. | 400 days. |

The site also keeps your settings (for example leaderboard filters, the last box position and the
schedule you chose) in your browser's local storage. They stay on your device. We use no
advertising, marketing or tracking cookies.

## Who Can See What

| Data | Who can see it |
|------|----------------|
| Email address | You, administrators, and the organisers of competitions you enter. Never shown on your profile. |
| Name, country, photo, biography, best flights and competitions | Logged-in users. |
| Flight scores, date, flying-field position | Logged-in users. |
| Flown path of a flight | Logged-in users, if you chose "view flown" or "view analysis" for that flight. |
| Log file and full analysis of a flight | Logged-in users, if you chose "view analysis" for that flight. Viewing other pilots' flights is limited to a few a day. |
| Competition results | Logged-in users, and everyone if the director makes them public. |
| Entry list (name, country, classes) | Logged-in users, and everyone once the information page is published. |
| Entry answers, payment and notes | You, the competition's directors and administrators. |

You, the directors of a competition your flight is in and administrators can always see your
flights in full.

## Who We Share It With

- **Organisers** of competitions you enter, as described above. They decide what to do with your
  entry details, and are responsible for that.
- **Stripe**, for online payments.
- **IONOS**, which hosts our servers and sends our emails. [Data centre location.]
- **Google**, which we send a flying field's position (without anything about you) to look up its
  height above sea level.
- **Partner applications**, such as AcroWRX, only when you use them with FC Score: for example
  when you send a flight from AcroWRX, or ask FC Score to send your scores back to it.
- **Map and font providers.** Some pages load map images from CARTO, OpenMapTiles and Esri, and,
  on browsers without flag emojis, a font from jsDelivr. Your browser contacts them directly, so
  they see your IP address and which part of the map you are looking at.

We do not sell your data and do not use it for advertising.

Some of these providers (Stripe and Google, for example) may handle data outside the UK. They do
so under the safeguards UK law requires, such as approved contract terms.

## How Long We Keep It

| Data | Kept |
|------|------|
| Your account and profile | Until you ask us to delete it. |
| Flights | Until you delete them, or your account is deleted. |
| Log-in sessions | 30 days without use, 90 days at most. |
| Email verification and password links | They stop working after 1 hour. |
| Competition results | As long as the competition is on FC Score. If your account is deleted, your results stay under "Deleted User". |
| Competition entries | [Decide, for example: answers and notes removed 12 months after the competition ends; amounts kept as long as the law needs for the organiser's and our records.] |
| Payment references | With the entry. |
| Usage statistics | In memory, up to 14 days. |
| Analysis feature records | 90 days, then only daily totals with no personal data. |
| Web server logs | 14 days. |
| Backups | The most recent backup of each server, on the same server, replaced at each update. |

!!! warning "Review note: retention"
    - Entries have no retention period in the code: they are kept for ever, and survive account
      deletion with the answers and director notes. Pick a period; the code needs a clean-up job
      to match.
    - Application logs hold email addresses and entry answers. They live inside the containers
      and go at each update; say so, or stop logging them.
    - Records of which flights a user viewed (for the daily limit) are only cleared when that user
      next views a flight.
    - Check on the server that the web server log really is rotated after 14 days, and that the
      old per-API logs are gone.

## Your Rights

You can ask us to:

- give you a copy of your data;
- correct it (you can change most of it yourself in your profile);
- delete your account;
- stop or limit some uses of it, or move it to another service.

Email **thomasdavid0@gmail.com**. We answer within a month.

When we delete an account we remove your email, password and profile, delete the flights you
uploaded and their log files, and replace your name with "Deleted User" in competition results.

!!! warning "Review note: deletion"
    - Deleting an account removes flights without removing the stored log files of recordings
      (it does not use the normal flight deletion). Fix before this paragraph is true.
    - Entries and director notes stay. Decide whether account deletion should remove them.
    - Pilot records created by directors or partners can't be deleted by any route.

If you are unhappy with how we handle your data, please tell us first. You can also complain to
the Information Commissioner's Office: <https://ico.org.uk/make-a-complaint/>.

## Children

[Decide: for example "Pilots under 13 need a parent or guardian to register and manage the
account for them."]

## Changes

We will post any change here and say on the site when it matters. Last updated: [date].

!!! warning "Review note: other points"
    - Verification and password-reset emails copy the admin mailbox, including the link. Stop
      copying them before publishing.
    - The web server log includes the query string, so the verification and reset links (with
      their tokens) are logged for 14 days. Drop the query string from the log, or say so.
    - The cookie message says only necessary cookies are used, which is true, but should link
      here because of the usage statistics.
    - Link this page from the registration form, the cookie message, the entry form and the
      Payments page once it is published.
    - Check whether the company needs to pay the ICO's data protection fee (and whether you still
      need to as well, for the donations):
      <https://ico.org.uk/for-organisations/data-protection-fee/>.
