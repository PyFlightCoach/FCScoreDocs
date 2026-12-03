# Payments

Where online payment is available, pilots can pay their entry fee by card when they enter a competition. This page explains how a competition director (CD) sets that up, where the money goes and how refunds work.

Online payment is being switched on in stages. If you cannot see **Payments** in your user menu, or **Pay online with Stripe** in the entry settings, it is not available to you yet. You can still take entries with **Free entry**, or with **Pay the organiser directly (offline)**. See [Entries](entries.md).

## How the Money Flows

- The organiser is the seller. The pilot pays into **the organiser's own payment account**, which the CD connects to FC Score. FC Score never holds the entry fees.
- Payments are made through Stripe, a payment service. The pilot pays by card on Stripe's own page and does not need an account there.
- Stripe's own charge for handling each payment is taken from the organiser's account, not from the pilot.
- Refunds and disputes are the organiser's to deal with. See below.
- If the organiser chooses to give something to FC Score, it is taken from the class fees. See below. The organiser decides this, and everyone can see the choice.

For example, a pilot pays a class fee of 40.00 and the organiser has chosen to give 5%. The pilot pays 40.00. FC Score receives 2.00. The rest goes to the organiser's account, less Stripe's own charge.

## Connecting a Payment Account

Only CDs and administrators can connect an account. Choose **Payments** in the user menu (the person icon in the top navigation bar). The **Payments** page lists the accounts you can use and what each still needs.

To connect a new one:

1. Click **Connect a Stripe account**.
2. Enter the **Name of your club or contest**, and choose the **Country of your organisation**.
3. Under **Website to give Stripe**, choose one of your published competition pages, or **None: I will enter it at Stripe**. Stripe asks for a website. If you have none, use a competition's information page. Publish it first, and show on it who runs the competition, how to contact them, the fees and the refund policy. See [The Information Page and Public Results](info_page.md).
4. Click **Connect with Stripe**.

FC Score then takes you to Stripe to give the details of your organisation and bank account. When you finish, Stripe brings you back to the **Payments** page, which reads the account's new state. Stripe's suggested answers, if it asks:

- **Business type**: what your organisation legally is. If nothing is registered and you run the contest yourself, choose individual.
- **Industry**: sports and recreation.
- **Website**: your club's website, or the competition page above.
- **Bank account**: the one the entry fees should be paid into.

Each account on the page shows its name, country, currency and badges for where it stands:

| Badge | Meaning |
|-------|---------|
| **Details submitted** or **Details missing** | Whether you have given Stripe the details it needs. |
| **Can take payments** or **Cannot take payments yet** | Whether pilots can pay into the account. |
| **Payouts enabled** or **Payouts not enabled** | Whether Stripe can pay the money out to your bank. |
| **Disabled** | An administrator has switched the account off. |

If an account is not finished, click **Continue setup** to go back to Stripe. Click **Refresh from Stripe** to read the account's current state. If the set-up link has expired, FC Score opens a new one.

### Sharing an Account

Under **Who can use this account for their competitions** the page lists the owner and the other CDs who may use the account. The owner clicks **Add a director** to add another CD, for example a second director of the same club. The owner, or the CD themselves, can click **Remove** to stop a CD using the account.

### Choosing the Account for a Competition

In the competition's **Entry settings**, choose **Pay online with Stripe**, then pick the account under **Stripe account**. Only accounts that are not disabled are listed. If the account cannot take payments yet, the settings say so, and pilots are not offered online payment until it can. If you have no account, the settings link to the **Payments** page.

## What FC Score Gets

FC Score is free to use, and covers its costs with donations. The organiser of a competition with online payment can choose to give something from the entry fees. In **Entry settings**, under **What FC Score gets**, choose one of:

- **Nothing**.
- **A percentage of each online entry fee**.
- **A fixed amount for the whole competition**.

The rules are:

- Only online payments can give anything. **Free entry** and **Pay the organiser directly (offline)** give nothing to FC Score.
- It comes from the class fees, after any discount. It is never taken from extras.
- FC Score never takes more than half (50%) of the class fees. A percentage can be at most 50%.
- With a fixed amount, FC Score takes its share from each online payment until the amount is reached. If the entry fees are not enough to reach it, FC Score receives less.
- The organiser does not send anything. It is taken from the payment automatically.
- When the organiser refunds a payment, FC Score's share goes back in proportion.
- The pilot pays nothing extra. It comes out of the entry fee.
- The choice is public. The competitions list shows a badge such as **FC Score 5%**, the entry form and the **Info** view say what the organiser has chosen, and once FC Score has received something, the **Info** view adds how much so far.

The contribution goes to the operator of FC Score. The [Organiser Terms](../../legal/organiser-terms.md) set out these rules, and what organisers agree to when they take entries.

## Refunds, Withdrawals and Disputes

The organiser decides on refunds, and the refund policy that the organiser wrote tells pilots what to expect.

- **Refunding.** In **Entries**, click **Refund** on an entry paid online. Choose the amount, or leave it empty to refund all of what is left, then click **Refund**. The money goes from your payment account back to the pilot's card, and FC Score's share goes back in proportion. You can also refund in your Stripe dashboard.
- **Withdrawing.** A pilot who withdraws keeps no place, but the payment is not refunded automatically. The entry shows **Refund requested**, so you can decide. When you click **Withdraw** on an entry yourself, that does not refund it either.
- **Disputes.** If a pilot's bank disputes a payment, the entry shows **Dispute** and its state. You handle it in your Stripe dashboard.
- **Offline payments.** You record these yourself with **Paid**, **Waive** and **Unpaid**. Any refund is between you and the pilot, outside FC Score.

If you leave online payment after some entries were paid, those entries stay paid and the refunds stay with you.
