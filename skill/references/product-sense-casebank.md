# Product Sense Cases

Eight cases on designing, improving, testing and measuring products, plus a short guide to presenting a product case.

All figures are `[ILLUSTRATIVE]`. Related: `product-management-toolkit.md`, `product-rca-casebank.md`, `india-pm-cases.md`.

## Contents
- [How to answer](#how-to-answer)
- Design: [1 Caring from a distance](#1-design-caring-from-a-distance) · [2 A library for teenagers](#2-design-a-library-app-for-teenagers)
- Improve: [3 City parking](#3-improve-a-city-parking-app) · [4 Licence renewal](#4-improve-an-online-licence-renewal)
- Test: [5 Suggested groups](#5-test-suggested-groups)
- Decide: [6 A family plan](#6-decide-a-family-plan)
- Measure: [7 Offline maps](#7-measure-offline-maps)
- Discuss: [8 A product you admire](#8-discuss-a-product-you-admire)
- [Presenting a product case](#presenting-a-product-case)

## How to answer

1. **Goal.** What should change, for whom, and how would we know?
2. **People.** Name two or three groups who behave differently. Pick one and say why.
3. **Problem.** Describe the moment it goes wrong for them.
4. **Options.** Offer three that differ in kind, not three versions of one idea.
5. **Choice.** Pick one using impact, effort and risk.
6. **Proof.** The cheapest test, the number to move and the number to protect.

Interviewers forgive an ordinary idea with sharp reasoning. They rarely forgive a long list with no choice.

---

## 1. Design: caring from a distance

**Prompt.** Design a product for adults who look after a parent living in another city.

**People.** The daughter or son who worries, the parent who wants independence, the neighbour who helps. Start with the parent. If they feel watched, they will switch it off.
**Moment.** The daily call where the child asks "Did you take your tablets?" and the parent feels checked on.
**Options.** (a) A tablet box that notices when it is opened. (b) A shared weekly plan of visits, appointments and refills. (c) A monthly paid visit with a short report.
**Choice.** Start with (b). It needs no hardware, gives the neighbour a role and shows which tasks go wrong most.
**Proof.** Forty families for six weeks. Move: weeks with every task covered. Protect: the parent's own rating of independence.
**Trap.** Designing for the buyer and forgetting the person who has to live with it.

## 2. Design: a library app for teenagers

**Prompt.** A city library's app is used by adults. Design something teenagers would use.

**People.** Students under exam pressure, readers with niche interests, teenagers who need a quiet place. Choose the last group. Schools and shops already serve the others.
**Moment.** 4 pm, noisy home, nowhere to sit without buying something.
**Options.** (a) Live seat availability with a two-hour hold. (b) Reading challenges. (c) Homework help by chat.
**Choice.** (a). It solves a real need, uses space the library already has, and brings teenagers through the door where books can do their work.
**Proof.** Two branches for one term, with a paper sign showing free seats before any app is built. Move: weekly visits by under-18s. Protect: complaints from other users.
**Trap.** Adding points and badges to something they do not need.

---

## 3. Improve: a city parking app

**Prompt.** Of drivers who open a city's parking app, only 38% finish paying. Improve it.

**Find the step.** Of 100 drivers who open the app: 90 find the zone, 58 finish registration, 52 enter a number plate, 38 pay.
```calc
Lost at the zone step: 100 − 90 = 10
Lost at registration: 90 − 58 = 32
Lost at the plate step: 58 − 52 = 6
Lost at payment: 52 − 38 = 14
Share of losses at registration: 32 ÷ 62 = 52%
```
**Moment.** Standing in the rain, asked to create a password.
**Options.** (a) Pay as a guest by phone wallet and register later. (b) Shorter registration. (c) A code on the sign that opens the right zone.
**Choice.** (a) first, then (c). Guest payment removes the largest loss and helps payment too.
**Proof.** Test in five zones. Move: share who pay. Protect: unpaid parking and wrong-zone fines.
**Trap.** Improving the home screen, where almost nobody leaves.

## 4. Improve: an online licence renewal

**Prompt.** A government office moved licence renewal online. Phone calls went up. Why, and what would you do?

**Think.** Calls rise when people start online and get stuck, or do not trust that it worked. Ask what callers say.
**Data on request.** 45% of calls ask "Did you receive my form?" 30% are about photo rejection. 25% are other. There are 12,000 calls a week. Assume fixing a cause stops two thirds of its calls.
```calc
Calls addressed by a status page and instant photo check: 45% + 30% = 75%
Calls a week if two thirds of those stop: 12,000 × (1 − 75% × 67%) = 5,970
```
**Choice.** Send an immediate receipt with a date by which the licence will arrive, and check the photo before the form is sent. Both are cheap and need no change to the back office.
**Proof.** Move: calls per 100 renewals. Protect: completion rate among people over 70 and people using screen readers.
**Trap.** Measuring success by the share of renewals done online. People were already going online. They just did not feel finished.

---

## 5. Test: suggested groups

**Prompt.** An app for amateur choirs wants to suggest groups to new members. How would you test whether it helps?

**Decide what "helps" means.** Joining is easy to move and means little. Use attending a rehearsal within 30 days. Today 8% do.
**Size the test.** To detect a rise from 8% to 9% with the usual 5% and 80% settings, a handy rule is 16 × p × (1 − p) ÷ difference².
```calc
People per group: 16 × 8% × 92% ÷ 1%^2 = 11,776
Total: 2 × 11,776 = 23,552
Weeks at 3,000 new members a week: 23,552 ÷ 3,000 = 7.9
```
**Plan.** Split by city, not by person, because members talk and groups fill up. That needs more people, so test in 30 pairs of similar cities. Wait for the full 30 days before reading the result.
**Decide in advance.** Ship if attendance rises by a point or more and established choirs do not report overcrowding.
**Trap.** Stopping as soon as the result looks good, or celebrating more joins with no more singing.

---

## 6. Decide: a family plan

**Prompt.** A password manager charges $36 a year. Should it launch a family plan for five people at $60?

**What must be true.** Enough households pay more than they do now to cover single customers who switch.
**Data on request.** 1,000,000 paying customers. 6% live with another payer. Survey: 9% of single payers would switch, and the plan would bring 70,000 new households. Cost to serve is $4 per person. Family plans average 3.2 active people. Yearly loss of customers: 22% single, about 12% expected for families.
```calc
Contribution, single: 36 − 4 = 32
Contribution, family: 60 − 3.2 × 4 = 47.2
Gain from switchers with no other payer at home: 1,000,000 × 9% × 94% × (47.2 − 32) = 1,285,920
Loss from pairs who merge into one plan: 1,000,000 × 6% × 9% ÷ 2 × (64 − 47.2) = 45,360
New households: 70,000 × 47.2 = 3,304,000
Value of a single customer: 32 ÷ 22% = 145
Value of a family: 47.2 ÷ 12% = 393
```
**Answer.** Launch. Switching helps rather than hurts, and families stay longer because leaving means moving everyone. The 70,000 is the weakest number, so launch in two countries first.
**Trap.** Assuming a family plan loses money because five people share it. Cost to serve is small.

---

## 7. Measure: offline maps

**Prompt.** A maps app lets people download areas for use without signal. How would you measure success?

**Start with the promise.** "You will not get lost when signal fails."

| Level | Measure | Why |
|---|---|---|
| Main | Trips completed with no signal, as a share of trips that lost signal | It is the promise |
| Early sign | Share of trips to weak-signal areas with a map already downloaded | Moves sooner |
| Health | Storage used, out-of-date maps opened | Shows hidden cost |
| Protect | Battery complaints, removals of the app | Must not get worse |

**Do not use** the number of downloads. People download a map, never need it, and the number looks wonderful.
**Follow-up.** "The main measure is flat but downloads doubled." People are downloading places with good signal. Suggest downloads from booked trips instead of from the current location.

---

## 8. Discuss: a product you admire

**Prompt.** Tell me about a product you admire and how you would improve it.

Choose something you use weekly and can criticise. A humble product often works better than a famous app.

| Part | Time | Say |
|---|---|---|
| What it does and for whom | 15 seconds | One sentence |
| The clever choice | 40 seconds | A decision with a cost, and why it was right |
| How it makes money or meets its goal | 15 seconds | One number if you know it |
| Its real weakness | 30 seconds | Who it fails, and when |
| Your change | 40 seconds | One change, one test, one measure |

**Example, a kitchen timer with one dial.** The clever choice is what it leaves out: no display, no modes, so it works with wet hands and no learning. It fails people with poor hearing. I would add a strong vibration when it sits on a counter, test it with ten older cooks, and count missed alarms.

**Trap.** Listing features. The interviewer wants to hear why somebody chose them.

---

## Presenting a product case

For a take-home or competition, five pages are enough.

1. **The decision.** What you recommend, the expected effect and what you need.
2. **The evidence.** Who has the problem, how often, and one chart that proves it.
3. **The choice.** Options considered and why this one won.
4. **The product.** The main journey in three or four screens.
5. **The test and the money.** First experiment, stop rule, cost and value.

Put research, extra screens and calculations in an appendix. If a page has no decision or evidence on it, cut it.
