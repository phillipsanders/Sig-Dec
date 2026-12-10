# PRD: Close a savings account in the app

| | |
|---|---|
| Team | Savings |
| Product manager | Savings product manager |
| Design | Mobile app design |
| Reviewers | Savings, Payments, Customer care |
| Status | Ready for design |
| Last updated | 1 December 2026 |

## Background

Today a customer who wants to close a savings account has to call customer care or visit a branch. Last
year customer care took about 14,000 closure calls, with an average handling time of 11 minutes. In the
quarterly survey, closing an account was the task customers rated hardest to do with Harbor, and the
most common comment was that it "felt like they did not want me to leave".

Most of the people who close a savings account are not leaving Harbor. They have reached a goal, they
want the money in their current account, or they are tidying up accounts they no longer use. They
expect to do it in the app in a couple of minutes.

## Problem

Customers cannot close a savings account themselves. When they call, they are often unsure what happens
to the money, to the payments linked to the account, and to its history, and agents spend much of the
call explaining it.

## Goals

1. Let a customer close a savings account from the app, from start to finish, without contacting us.
2. Make the outcome clear before the customer commits: how much they will receive, where it goes and
   what happens to everything linked to the account.
3. Use the closing flow as a natural moment to tidy saved payees, which customers often request.

## Non-goals

- Closing current accounts, business accounts or credit products.
- Paying the closing balance to an account at another bank. In this release the balance always goes to
  the customer's Everyday current account.
- Reopening a closed account.
- Changes to interest rates or how interest is worked out.

## Users

Customers with at least one savings account, using the app on a phone. They range from people who check
their savings once a month to people who manage several pots and many payees. Many close an account
straight after reaching a savings goal, and they are in a good mood when they start.

## User stories

- As a customer who has reached my goal, I want to close my savings account and see the money arrive in
  my current account, so that I can spend it.
- As a customer, I want to see what I will receive before I close, so that there are no
  surprises.
- As a customer with many saved payees, I want to clear out the ones I no longer use while I am tidying
  up, without it taking long.
- As a customer, I want to know what happens to the regular payment that goes out of this account.
- As a customer, I want to know what happens to the account's statements.

## The flow

A flow of five screens. The order below is a suggestion; design may change it.

1. **Savings account.** The account the customer is closing, with a clear way to start closing it.
2. **Closing balance.** What the customer will receive and where it will be paid.
3. **Tidy payees.** An optional step to clear saved payees in bulk.
4. **Review and close.** Everything that will happen, and the close button.
5. **Closed.** The outcome.

## Requirements

- R1. The customer starts from the savings account and chooses to close it.
- R2. The final balance is shown as one clear figure, with the account where it will be paid.
- R3. Before closing, the customer can tidy their payees. Selected payees are removed in bulk, with an undo
  message so the list stays fast to manage.
- R4. A payee can be archived instead of removed.
- R5. The standing transfer from this account is shown, and the customer is told what will happen to it.
- R6. A short line explains that closing is final.
- R7. The close button stands out in the brand colour.
- R8. The last screen tells the customer the account is closed and what happens to its statements.
- R9. Interest is calculated according to the rules of each market.

## Content and tone

- Plain, warm language. Short sentences. No banking jargon such as "redemption" or "disbursement".
- Show amounts with the currency symbol and cents, for example €1,250.00.
- Write dates as day and month, for example 15 December. Add the year only when it is not this year.
- Name accounts by the name the customer gave them, for example "Rainy day savings".
- Celebrate the goal where it fits, but use a calm tone on the screens that deal with money.

## Accessibility

- Meet WCAG 2.2 AA.
- Every interactive element has a touch target of at least 44 by 44 points.
- The reading order on every screen follows the visual order for screen readers.
- Text scales up to 200% without loss of content.

## Analytics

Events: `close_started`, `close_balance_viewed`, `payees_tidied` (with count), `close_reviewed`,
`close_completed`, `close_abandoned` (with the last screen seen).

## Success measures

- 60% of savings account closures happen in the app within six months of launch.
- Closure calls to customer care fall by 40%.
- 85% of customers who start the flow complete it.

## Dependencies

- The core banking closure service returns the final balance, the payout account, the account's standing
  transfers and any payments on their way in or out.
- The payee service supports removing several payees in one request.
- Statements are served by the documents service.

## Platforms

iOS and Android phones, portrait. Design the light theme first.

## Data for the designs

| Item | Value |
|---|---|
| Today | 8 December 2026 |
| Account to close | Rainy day savings, GB82 HRBR 4012 7531 9264 58, a joint account with Alex Moreau |
| Final balance | €12,480.36, including €38.12 interest to date |
| Paid to | Everyday current account, GB29 HRBR 4012 7588 1234 07 |
| Standing transfer | €450.00 monthly to Green Lane Lettings (rent), next on 15 December |
| Payment on its way in | €200.00 from Priya Shah, expected on 10 December |
| Statements | 35 monthly statements, January 2024 to November 2026 |
| Payees | Alex Moreau, City Water, Priya Shah, Old gym membership, Corner Yoga |
