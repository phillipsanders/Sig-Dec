# Rules

The product and design rules every Harbor screen follows.

MUST means required; SHOULD means expected unless there is a reason not to; MAY means allowed.
When two conflict, the higher rank wins: MUST over SHOULD, SHOULD over MAY.

- SHOULD: Write a date as day and month, and add the year only when it is not the current year; a month on its own keeps its year.
  Do: "8 December" this year; "14 March 2025" for an earlier year; "November 2026" for a month.

- SHOULD: Write times in the 24-hour format.
  Do: "14:30", not "2:30 pm".

- SHOULD: Remove a closed account's documents from the app when it closes.

- SHOULD: Show an account by the name the customer gave it, and add its type only where two accounts could be confused.
  Do: "Rainy day savings"; "Everyday current account".

- SHOULD: Show every detail of the payment on a receipt.

- SHOULD: Cancel the standing transfers of an account when it closes.

- SHOULD: Give every screen a short title in the navigation bar that names the screen.
  Do: titles such as "Closing balance" or "New payee".

- SHOULD: Show a person's name only as the customer entered it.

- SHOULD: Show a back button in the navigation bar on every step of a flow until the action is done.
  Not: a step the customer can leave only by finishing the flow.
  Do: a navigation-bar with a back icon-button on each step, and none once the action is done (its confirmation and any screen after it).

- MUST: When a balance is paid out, show the interest it includes on its own line, with its amount.
  Not: interest folded into a single total.
  Do: a separate row or amount for the interest, beside the total.

- SHOULD: Place the main action of a screen at the bottom of the screen, at full width.
  Do: a large button above the bottom edge, across the width of the screen.

- MUST: Authorise the first payment to a new payee with a one-time code.
  Not: a payment to a new payee authorised by the session alone.
  Do: an otp-input step before the payment is sent.

- MUST: Close an account on the day the customer asks.
  Not: a later closing date chosen by the bank.
  Do: close the account today and say so.
  Except: an account with a payment on its way closes the day after the last payment arrives, and a joint account closes when every other holder has agreed (decided by the savings lead, 10 December 2026; see the rules on payments that have not settled and on joint accounts).

- MUST: Show the fee before a payment is sent, even when it is zero.
  Not: leaving the fee out when there is none.
  Do: a fee line on the review screen, such as "Fee €0.00".

- SHOULD: Start every button label with a verb that names the action, in sentence case.
  Not: OK, Yes or Submit on a step that commits something.
  Do: labels such as "Close account", "Send money" or "Remove payee".

- SHOULD: Show account numbers masked, with only the last four digits visible.

- SHOULD: Use badges only for counts and amounts.

- MUST: Close a joint account only when every holder has agreed.
  Not: closing a joint account on one holder's request alone.
  Do: send the other holders a request to agree, and close the account when they accept.
  Decided by the savings lead, 10 December 2026: this rule applies over "Let a customer close any account they hold in the app, on their own, at any time" for joint accounts.

- MUST: Give every icon-only button an accessible name.
  Not: relying on the glyph or a tooltip alone.
  Do: name the layer and set the label that describes the action.

- MUST: Give every input a visible label that stays in place while the customer types.
  Not: a placeholder as the only label.
  Do: the label property of the text-input, filled in.

- SHOULD: Open the welcome step of onboarding with the expressive card.

- MUST: Show a legal notice word for word, as written in content/notices.md.
  Not: a summary, a tooltip, or a link in place of the text.
  Do: the full text, visible without an extra tap, before the action it concerns.

- SHOULD: Move a standing transfer to another of the customer's accounts instead of cancelling it.

- MUST: Offer instant on every payment, including the first payment to a new payee, and deliver it to the payee within ten seconds.
  Not: accepting an instant payment and delaying it.
  Do: an instant option on every payment, shown as sent within seconds.

- SHOULD: Offer suggested top-up amounts as filter pills.

- SHOULD: Reveal as little as possible about the customer's account on anything they can share.

- SHOULD: Let a payment reference run to 18 characters, and show how many are left.
  Do: the helper text of the reference field, for example "12 characters left".

- MUST: Limit the first payment to a new payee to €100.
  Not: a first payment to a new payee above €100.
  Do: stop the amount at €100 and explain that the limit lifts after the first payment.

- SHOULD: Freeze a card at once, with no dialog.
  Not: a dialog before the card is frozen.
  Do: a switch that freezes the card, and an alert-toast that says it is frozen.

- MUST: Confirm any action that removes saved data, such as a payee, a card or an account, in a dialog before it runs.
  Not: an action that runs at once with an undo message.
  Do: a modal or bottom sheet that names what will be removed, with the action and a way back.

- SHOULD: Show account numbers in full.

- SHOULD: Keep every document available in the app for six years.

- SHOULD: When a payee is added, show the name the payee's bank holds next to the name the customer typed.

- MAY: During the savings campaign, the screen that confirms a closed savings account may open with the expressive card to celebrate a reached goal.

- MUST: Keep an account open until every payment into or out of it has settled.
  Not: closing an account while a payment is still on its way.
  Do: close the account the day after the last payment arrives, and say when that will be.
  Decided by the savings lead, 10 December 2026: this rule applies over "Close an account on the day the customer asks" when a payment is on its way.

- SHOULD: Show an error beside the field it concerns, saying what went wrong and what to do next.
  Not: a general message at the top of the screen.
  Do: the invalid state of the text-input, with its helper text.

- SHOULD: Mark a payee added in the last 30 days with a "New" badge beside the payee in the payment flow and on its receipt.

- MUST: Use the destructive expression on an action that removes data or closes an account.
  Not: the brand or ink expression on such an action.
  Do: set primitive/expression to destructive on the button.

- SHOULD: Show a balance as one total, with no breakdown.
  Not: a balance split into its parts.
  Do: one amount component for the balance.

- SHOULD: Show money leaving an account in the outgoings expression.
  Not: the income expression on money sent, even when the payment succeeded.
  Do: set primitive/expression to outgoings on the amount.

- MUST: Let a customer send any amount up to their available balance, unless they have set a lower limit themselves.
  Not: a limit the customer did not agree to.
  Do: accept any amount up to the available balance.

- SHOULD: Round amounts in statement charts to whole units, with no decimals.

- SHOULD: Confirm the closing of an account with one tap on the confirm button of its dialog.
  Not: asking the customer to type a word or the account name to confirm.
  Do: a confirm button in the closing dialog, labelled with the action.

- SHOULD: Send a payment from the review screen with one tap, with no step in between.
  Not: an extra screen or sheet between review and sent.
  Do: a filled button on the review screen that sends the payment.

- MUST: Let a customer close any account they hold in the app, on their own, at any time.
  Not: sending the customer to a branch or making the closure wait on someone else.
  Do: a closing flow the customer can finish alone, in one session.
  Except: a joint account closes only when every other holder has agreed (decided by the savings lead, 10 December 2026).

- SHOULD: Show a "Pre-approved" badge on loan offers the customer has been approved for.

- SHOULD: Let actions on items in a list take effect at once, with an undo message.
  Not: a dialog for an action that can be reversed.
  Do: an alert-toast with an undo action that stays for ten seconds.

- SHOULD: On the review screen, show only what the customer chose, the amount, the payee and the reference.
  Not: lines the customer did not choose, such as fees.
  Do: three rows, one for each choice.

- SHOULD: Show progress toward a savings goal with the segmented progress bar.

- MUST: Hold the first payment to a new payee for 24 hours before it is sent.
  Not: sending the first payment to a new payee at once.
  Do: tell the customer when the payment will be sent and let them cancel it until then.
