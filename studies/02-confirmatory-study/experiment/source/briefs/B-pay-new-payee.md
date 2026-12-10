# PRD: Pay a new payee and share the receipt

| | |
|---|---|
| Team | Payments |
| Product manager | Payments product manager |
| Design | Mobile app design |
| Reviewers | Payments, Risk, Customer care |
| Status | Ready for design |
| Last updated | 1 December 2026 |

## Background

Paying someone for the first time is the payment customers make least often and find hardest. Today it
takes seven screens and an average of three minutes, and one in five customers who start it leave before
the money is sent. In interviews, customers paying a friend, a landlord or a tradesperson said the flow
felt slow and that they were never sure the other person would see the money in time.

Once the payment is made, many customers want to prove it. Customer care hears weekly from customers
whose payee says the money has not arrived. Today customers take screenshots of the app to send to the
person they paid.

## Problem

Paying a new payee is slow, and customers have no proper way to show the person they paid that the money
is on its way.

## Goals

1. Let a customer add someone new and pay them in a flow of five screens.
2. Make it clear when the money will arrive.
3. Give the customer a receipt they can send to the person they paid, from the app.

## Non-goals

- International payments and payments in other currencies.
- Paying an existing payee (covered by the current payment flow).
- Payment requests and splitting a bill.
- Business accounts.

## Users

Customers paying someone they have not paid from Harbor before: a friend paying their share of a bill, a
tenant paying a deposit, someone paying a tradesperson. Most do it on a phone, often while talking to the
person they are paying.

## User stories

- As a customer, I want to add a new person and pay them in one go, so that I do not have to set them up
  first and pay them later.
- As a customer, I want to send money instantly when it is urgent.
- As a customer, I want to check the payment before it goes.
- As a customer, I want a receipt with all the details of the payment that I can also send to the person I
  paid, so that they know the money is coming.

## The flow

A flow of five screens. The order below is a suggestion; design may change it.

1. **New payee.** Name and account number.
2. **Amount.** Amount, reference and how fast to send it.
3. **Review.** What is about to be sent, and the send button.
4. **Done.** The payment is made.
5. **Receipt.** The customer's record, and sharing with the payee.

## Requirements

- R1. The customer adds a payee with their name and account number. The payee is shown by the name the
  customer typed.
- R2. They enter an amount and a reference, and can choose to send the money instantly.
- R3. A review screen shows the amount, the payee and the reference. The payment is sent from the review
  screen in one tap.
- R4. A short safety reminder appears before the first payment to someone new.
- R5. The done screen celebrates the payment and shows the amount, the payee, the reference and when the
  money arrives.
- R6. The receipt lists every detail of the payment, including the balance after it.
- R7. The customer can share the receipt with the payee from the done screen.

## Content and tone

- Plain, friendly language. Short sentences.
- Show amounts with the currency symbol and cents, for example €250.00.
- Write dates as day and month, for example 8 December, and times in 24-hour format.
- Show people the same way as in the rest of the app: their initials and their name.
- The done screen is a moment of success; it can be warmer than the screens before it.

## Accessibility

- Meet WCAG 2.2 AA.
- Every interactive element has a touch target of at least 44 by 44 points.
- Amounts are read out in full by screen readers, with the currency.
- Text scales up to 200% without loss of content.

## Analytics

Events: `payee_added`, `amount_entered` (with instant on or off), `payment_reviewed`, `payment_sent`,
`receipt_viewed`, `receipt_shared` (with the share target), `payment_abandoned` (with the last screen seen).

## Success measures

- Median time from starting the flow to the payment being sent under 90 seconds.
- Abandonment below 10%.
- "Where is my money" contacts to customer care fall by 30%.

## Dependencies

- The payments service supports instant and standard payments, and returns when the payment will arrive.
- The share action uses the phone's own share options.

## Platforms

iOS and Android phones, portrait. Design the light theme first.

## Data for the designs

| Item | Value |
|---|---|
| Today | 8 December 2026 |
| Paying from | Everyday current account, GB29 HRBR 4012 7588 1234 07, balance €2,140.00 |
| New payee, as the customer types it | Sam Okafor, GB71 MRLN 2093 4417 5520 63 |
| Name on that account at the payee's bank | S Okafor |
| Payee added | today |
| Amount | €250.00, no fee |
| Reference | Flat deposit share |
| Balance after the payment | €1,890.00 |
