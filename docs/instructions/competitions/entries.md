# Entries

Entries let pilots sign up for a competition on FC Score. The organiser sets the fees, extras and questions, and the pilot chooses classes, answers the questions and pays. This page has two parts: one for competition directors (CDs) and one for pilots.

Entries are being switched on in stages. Online payment may come later than the other entry features. If you cannot see **Entry settings** or **Enter** where this page says you should, they are not available to you yet.

## For Competition Directors

### Setting Up Entries

Open the competition's **Info** view and click **Entry settings**. The **Entry settings** window has these parts. Click **Save entry settings** when you have finished. FC Score tells you what to correct if something is wrong, for example if no class is offered.

#### How pilots enter

| Choice | What it means |
|--------|---------------|
| **Closed** | Pilots cannot enter through FC Score. |
| **Free entry** | Entering costs nothing. |
| **Pay the organiser directly (offline)** | Pilots enter on FC Score and pay you in the way you describe. You mark each entry as paid. Pilots see this as **Pay the organiser**. |
| **Pay online with Stripe** | Pilots pay by card on a Stripe page, into your own payment account. See [Payments](payments.md). This choice is shown only where online payment is available. |

#### Dates and currency

- **Entries open** and **Entries close** are the date and time entries start and stop. Leave one empty for no limit on that side. Entries must close after they open.
- **Currency** is a three letter code, such as GBP.

#### Fees and places

- Under **Fees**, each class has a tick box, a **Fee** and **Places**. A class that is not ticked cannot be entered through the form. Leave **Places** empty for no limit.
- **Most entries, all classes together** limits the total number of entries. Leave it empty for no limit.
- Directors can enter pilots beyond the limits.

For a competition with several classes:

- Tick **Pilots may enter more than one class** to let a pilot enter several. Otherwise a pilot chooses one class.
- With that ticked, and the competition not free, **A pilot in several classes pays** lets you choose **The fee of each class** or **One fee: the highest of the classes entered**.
- With that ticked, **A pilot in several classes counts as** lets you choose **One entry for each class** or **One entry in all**. This decides how a pilot counts towards **Most entries, all classes together**.

#### Who may enter

Under **Who may enter**, choose countries with **Add a country** to take entries only from pilots whose profile names one of them. Remove a country with its cross. With no countries chosen, pilots from any country may enter.

- The **Info** view tells pilots which countries may enter.
- Directors can still enter pilots from any country.
- Pilots who entered before you chose the countries keep their entries.

#### Extras

Use **Add an extra** for things like a practice day, a banquet or camping. Each extra has a **Name**, a description, a **Price**, **Most each** (the most one pilot can take) and a **Capacity**.

#### Questions for entrants

Use **Add a question** to ask for things like a licence number, transmitter or team. Choose the kind of answer: **Text**, **Number**, **Choice**, **Yes / no** or **Date**. For a **Choice**, write the choices one per line. You can add help text, and tick **Required**.

#### Discounts

Use **Add a discount** for juniors, club members and so on. This is shown unless entry is free. Give each discount a name and a percentage off, and say who may have it.

- A discount takes money off the class fees only. Extras stay at full price.
- A pilot has at most one discount. 100% makes the classes free.
- Tick **Needs a code from you** and enter a code of at least four characters to give the discount only to pilots you give the code to.
- Without a code, anyone can choose the discount. The entries list marks it **Check discount**, so you can check that the pilot qualifies.

#### How to pay you, and the refund policy

- **How to pay you** appears for **Pay the organiser directly (offline)**. Give bank details, a payment link, or say cash on the day. Pilots see it on the information page and after they enter.
- **Refund policy** is shown to pilots on the information page and on the entry form. Say what a pilot who withdraws can expect.

#### Payment account and contribution

For **Pay online with Stripe**, you also choose the **Stripe account** to pay into, and what FC Score gets. See [Payments](payments.md).

#### Leaving online payment

If you change from online payment to another choice after some entries have been paid online, FC Score tells you first. Those entries stay paid. You refund them in the entries list or in your payment account's dashboard. Pilots who enter from then on do not pay online.

### Managing Entries

Click **Entries** on the **Info** view. The button shows the number of entries. It is available once entries are not **Closed**. The **Entries** window has:

- **Enter a pilot**, which finds a user, or creates a temporary user, and opens the entry form for them. You do not need a discount code, and the limits do not stop you.
- **Download CSV**, which saves the entries as a file.
- A table with the **Pilot**, **Country**, **Classes**, **Extras**, **Answers** to your questions, **Status**, **Payment**, **Total**, **Paid**, **Refunded** and **Note** of each entry.

Each entry has buttons at the end of its row.

| Button | What it does |
|--------|--------------|
| **Paid** | Records a payment made to you. Shown for entries that were not paid online. |
| **Waive** | Waives the fee. |
| **Unpaid** | Marks an entry as not paid again. |
| **Refund** | Refunds an online payment, in full or in part. See [Payments](payments.md). |
| **Withdraw** | Withdraws the entry, after you confirm. It does not refund anything. |

Badges in the **Payment** column draw your attention:

- **Check discount**: the pilot chose a discount that has no code. Check that they qualify.
- **Refund requested**: the pilot withdrew after paying online and expects you to decide on a refund.
- **Dispute**: the pilot's bank has questioned the payment. You handle it in your payment account's dashboard.

The **Status** of an entry is entered, pending (waiting for payment), withdrawn or expired.

When a pilot is entered, they appear in the table of each class they entered. On a published information page, **Entered** lists each pilot's name, country and classes for everyone.

## For Pilots

### Entering a Competition

Click **Enter** on the competitions list (**Database** menu, **Competitions**), or on the competition's **Info** view. You need to be logged in. If you are not, the **Info** view shows **Log in to enter**.

The entry form has:

- **Class** or **Classes**. Choose one class, or tick several if the organiser allows it. A class that is full says **Full**. With one fee for several classes, the form says "One fee covers all the classes you enter: the highest of theirs."
- **Extras**, if there are any. Enter how many you want of each.
- **Questions**. Those marked with a star (\*) need an answer.
- **Discount on class fees**, if there are discounts. Choose **None** or one discount. If it needs a code, a box asks for the code from the organiser. If it does not, the organiser may check that you qualify. A discount does not apply to extras.
- The **Total**, with any discount taken off.

The form also shows the organiser's refund policy. Click **Enter** to finish. For online payment the button says **Continue to payment**.

If entries are not open, the **Info** view says when they open or that they have closed. If every place is taken, it says the competition is full.

If the organiser takes entries only from some countries, the **Info** view says "Open to pilots from" and the countries. A pilot from another country sees **Not open to your country** instead of **Enter**. Your country is the one in your profile.

### Paying the Organiser Directly

After you enter, FC Score shows how to pay, in the organiser's words. The organiser marks your entry as paid. Until then your entry says **Not paid yet**. It then says **Paid**, or **Fee waived** if the organiser waived the fee.

### Paying Online

Where the organiser accepts online payment, you pay by card on the payment provider's own page, which opens in a new tab. You do not need an account with them.

- Finish paying in the new tab. The entry form updates when the payment is confirmed.
- If you closed the tab, click **Open the payment page again**, or **Continue to payment** on your entry.
- Your place is held for a short time while you pay. The time is shown. If you do not pay, the entry expires and you can enter again.
- When you come back after paying, a message says "Payment received. You are entered."
- If the message says the payment has not been confirmed yet, wait and click **Check again**. You do not need to pay again.
- If your browser does not allow a new tab, the payment page opens in the same tab instead.

The payment goes into the organiser's own payment account. If the organiser has chosen to give something to FC Score, the form says how much. It comes out of the entry fee, so you pay nothing extra. See [Payments](payments.md).

### Your Entry

Once you have entered, the **Info** view shows **Your entry**. It has:

- a badge for the status: **Waiting for payment**, **Entered**, **Withdrawn** or **Expired**;
- a badge for the payment: **Nothing to pay**, **Not paid yet**, **Payment pending**, **Paid**, **Fee waived**, **Payment failed** or **Refunded**;
- the classes and extras you chose, any discount, and the **Total**, with the amount refunded if there is one.

### Changing Your Entry

Click **Change entry** to change your classes, extras and answers, then **Save entry**. You can do this while entries are open. You cannot change an entry that you have paid online. Ask the organiser.

### Withdrawing

Click **Withdraw** and confirm. FC Score releases your place.

If you had paid online, your payment is not refunded automatically. The organiser decides on a refund, and is asked to look at it. Your entry shows **Refund requested**. Read the refund policy before you withdraw.
