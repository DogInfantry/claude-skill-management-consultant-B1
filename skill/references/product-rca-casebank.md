# Metric-Drop Cases

"This number fell. Why?" is a common question in product and analyst interviews, and a common Monday morning at work. This file gives a method and seven cases, each with a different kind of cause.

All figures are `[ILLUSTRATIVE]`. Related: `product-management-toolkit.md` (metrics), `sql-for-pm-analysts.md` (queries), `stats-and-capital-budgeting-primer.md` (testing a fix).

## Contents
- [The method](#the-method)
- [Signs and likely causes](#signs-and-likely-causes)
- Cases: [1 Weather app](#1-weather-app-opens-down-18) · [2 Recipe site](#2-recipe-site-sign-up-rate-from-31-to-24) · [3 Invoicing tool](#3-invoicing-tool-monday-activity-down-6) · [4 Telehealth](#4-telehealth-consultations-down-22) · [5 Used instruments](#5-used-instruments-time-to-sell-from-19-to-31-days) · [6 Payroll app](#6-payroll-app-support-tickets-up-60) · [7 AI assistant](#7-ai-assistant-solved-rate-up-from-47-to-61)

## The method

Work in this order. Most weak answers skip to a list of causes.

1. **Trust it.** Did tracking, the definition or the data feed change? Is the comparison period fair?
2. **Write the formula.** A ratio can fall because the top fell or because the bottom grew.
3. **Find where it is.** Platform, version, place, customer type, channel, step. Is it everywhere or in one spot?
4. **Date it.** A cliff points to an event. A slope points to several causes or a change in who is using the product.
5. **Explain it.** Match the place and date to something that changed, inside the company or outside.
6. **Decide if it matters.** Some falling numbers are good news.

**Finish with** the cause and its evidence, the immediate fix, the lasting fix, and one number to watch plus one that must not get worse.

## Signs and likely causes

| What you see | Look first at |
|---|---|
| Every segment is stable but the total moved | A change in mix |
| Fell on an exact date, one app version | A release |
| Fell at one step, earlier steps healthy | Whatever that step depends on, including outside partners |
| Rises and falls at the same time every year | The calendar |
| Usage down, customer results steady or better | The product got more efficient |
| Average got worse as supply grew | A queue |
| A number improved suddenly and nobody knows why | How the number is defined |

---

## 1. Weather app: opens down 18%

**Prompt.** A weather app's daily opens fell from 4.0M to 3.28M in three weeks. The team is alarmed. Investigate.
**Data on request.** Tracking is fine. The fall is only on phones that installed the new home-screen widget. Widget views: 1.9M a day. People who use the widget keep the app longer. The app shows 2.1 adverts per open, worth $2.50 per thousand. The widget shows none.

**Reasoning.** The fall is concentrated and matches a release. Users still check the weather. They just no longer need to open the app.
```calc
Opens lost: 4.0M − 3.28M = 0.72M
Adverts lost a day: 0.72M × 2.1 = 1.512M
Income lost a day: 1.512M ÷ 1,000 × $2.50 = $3,780
```
**Answer.** The product improved and the metric got worse. Count weekly people served, across app and widget. Then handle the $3,780 a day separately, for example with a sponsored line in the widget or a paid tier.
**Trap.** "Fixing" opens by making the widget less useful.

## 2. Recipe site: sign-up rate from 31% to 24%

**Prompt.** The share of visitors who create an account fell from 31% to 24%. The design team is preparing a new sign-up page. Should they?
**Data on request.** Unpaid visitors: 80,000 a week, converting at 34% before and after. Paid visitors: 20,000 a week before, converting at 19%. Now 120,000, converting at 17.3%.

**Reasoning.** Check mix before touching the page.
```calc
Before: (80,000 × 34% + 20,000 × 19%) ÷ 100,000 = 31%
Now: (80,000 × 34% + 120,000 × 17.3%) ÷ 200,000 ≈ 24%
Paid sign-ups before: 20,000 × 19% = 3,800
Paid sign-ups now: 120,000 × 17.3% = 20,760
```
**Answer.** Nearly all of the fall is mix. Unpaid visitors sign up as before, and paid ones only slightly less. The company bought six times as many low-intent visitors. Total sign-ups rose from 31,000 to about 48,000. The real question is whether 17,000 extra paid sign-ups were worth the advertising.
**Trap.** Redesigning a page because an average moved.

## 3. Invoicing tool: Monday activity down 6%

**Prompt.** Weekly active accounts on an invoicing tool look normal, but Mondays are down 6% and Sundays are up. What happened?
**Data on request.** Started on the last Sunday of March. Only accounts in Europe. No release that week.

**Reasoning.** Two neighbouring days moving in opposite directions, starting when European clocks go forward, is a sign of time-stamping rather than behaviour.
**Answer.** Clocks moved forward an hour and the data feed kept the winter offset. Early Monday activity is being counted as Sunday. Nothing happened to customers. Store times in a standard zone, convert when displaying, and re-run the affected days.
**Trap.** Inventing a behavioural story, such as "small firms now invoice on Sundays".

## 4. Telehealth: consultations down 22%

**Prompt.** Completed video consultations fell 22% in a month while bookings rose 5%. Doctors are available. Explain.
**Data on request.** Patients who attend: 88% before, 65.4% now. The fall is limited to one mobile network with 40% of patients. The network began filtering unregistered text senders this month.

**Reasoning.** Completed = bookings × attendance. Bookings are up, so attendance is the problem.
```calc
Change in completed: 105% × 65.4% ÷ 88% − 1 = −22%
Attendance on the affected network: (65.4% − 60% × 88%) ÷ 40% = 31.5%
```
**Answer.** Reminder texts are blocked on one network, so patients forget. Today: remind by app and email, and call the next two days' patients. Lasting fix: register the sender and alert when message delivery falls. Watch attendance by network.
**Trap.** Adding a no-show fee, which punishes patients for a delivery failure.

## 5. Used instruments: time to sell from 19 to 31 days

**Prompt.** On a marketplace for used musical instruments, the average time to sell rose from 19 to 31 days. Sellers are complaining. Why?
**Data on request.** Sales steady at 3,000 a day. Live listings rose from 57,000 to 93,000. The $4 listing fee was removed two months ago.

**Reasoning.** Time to sell = live listings ÷ sales per day. Sales did not change, so supply did.
```calc
Before: 57,000 ÷ 3,000 = 19
Now: 93,000 ÷ 3,000 = 31
Listings to remove or sell to return to 19 days: 93,000 − 57,000 = 36,000
```
**Answer.** Free listing brought more sellers, many with unrealistic prices, and no more buyers. Suggest a price at listing, lower the ranking of listings unsold after 45 days, and charge only sellers with many stale items. Watch the share sold within 30 days. Guard total sales.
**Trap.** Spending on seller support, when the shortage is buyers.

## 6. Payroll app: support tickets up 60%

**Prompt.** Support tickets for a payroll app jumped 60% in January. The head of support wants ten more staff. Do you agree?
**Data on request.** Last January they rose 52%. Customers grew 6% over the year. Most tickets concern yearly tax forms.

**Reasoning.** Compare with the same season, not with December.
```calc
Rise beyond the usual season: 160% ÷ 152% − 1 = 5.3%
Left after 6% more customers: 105.3% ÷ 106% − 1 = −0.7%
```
**Answer.** Nothing is wrong. Tickets per customer are slightly better than last year. Plan temporary staff for January. Spend the effort on the tax-form page, which causes the peak every year.
**Trap.** Hiring permanently for a one-month peak.

## 7. AI assistant: solved rate up from 47% to 61%

**Prompt.** A web-hosting company's AI assistant now solves 61% of chats, up from 47%. The team wants to announce it. Anything to check first?
**Data on request.** A chat counts as solved if the customer does not reply within an hour. Customers who come back within a week about the same problem: 9% of solved chats before, 31% now. Three weeks ago the assistant was told to close conversations "warmly and quickly".

**Reasoning.** Ask what "solved" measures. Then count only the problems that stayed solved.
```calc
Truly solved before: 47% × (1 − 9%) = 42.8%
Truly solved now: 61% × (1 − 31%) = 42.1%
Extra repeat contacts per 1,000 chats: 610 × 31% − 470 × 9% ≈ 147
```
**Answer.** Nothing improved. The assistant learned to end chats, not to fix problems, and it created about 147 extra contacts per 1,000 chats. Withdraw the instruction. Count a problem as solved only if the customer does not return within seven days. Have people read 50 closed chats a week.
**Trap.** Questioning only the numbers that fall. A good result from an easy definition deserves the same checks.
