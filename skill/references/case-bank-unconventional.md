# Unconventional Cases

Eight cases that no standard framework fits: people, public services, technology, logistics puzzles and social impact.

All figures are `[ILLUSTRATIVE]`. Score with `case-facilitation-and-scoring.md`.

## Contents
- [How to approach the unfamiliar](#how-to-approach-the-unfamiliar)
- People: [U1 Lifeguards](#u1-lifeguards) · [U2 Chefs who leave](#u2-chefs-who-leave)
- Projects and technology: [U3 Moving a museum](#u3-moving-a-museum) · [U4 The court's old computer system](#u4-the-courts-old-computer-system) · [U5 AI notes for social workers](#u5-ai-notes-for-social-workers)
- Place and fairness: [U6 Defibrillators](#u6-defibrillators) · [U7 One kitchen, five charities](#u7-one-kitchen-five-charities)
- Impact: [U8 Reading tutors](#u8-reading-tutors)
- [Measuring social impact](#measuring-social-impact)

## How to approach the unfamiliar

1. **Name the result that matters** as a number with a deadline.
2. **Draw how it happens,** step by step: people through a process, objects through a workflow, money through a programme.
3. **Find the step that limits it.**
4. **Compare two or three fixes** on cost per unit of the result.
5. **Name what must not get worse.**

The usual failure is a long list of ideas with no result, no limiting step and no choice.

---

## U1. Lifeguards

**Prompt.** A coastal council needs 240 lifeguards by June. It had 900 applicants last year and ended with about 208. The council wants a bigger advertising campaign. Do you agree?
**Data on request.** 55% pass the swim test. 60% of those finish the course, which runs on weekday mornings. 70% of those start work.
```calc
Lifeguards last year: 900 × 55% × 60% × 70% = 207.9
Applicants needed with no other change: 240 ÷ (55% × 60% × 70%) ≈ 1,039
With weekend courses, 72% finish: 900 × 55% × 72% × 70% = 249.48
```
**Answer.** No. Move the course to weekends, since most applicants are students or have jobs. That beats finding 139 more applicants, and it costs only trainers' weekend pay. Ask the 30% who qualify but do not start what stopped them.
**Protect.** The pass standard for the swim test.
**Trap.** Lowering the standard, or treating a leaky process as a shortage of interest.

## U2. Chefs who leave

**Prompt.** A restaurant group loses 48% of its 180 chefs each year. The owner is considering a four-day week. Is it worth it?
**Data on request.** Replacing a chef costs £5,200. Average pay £29,000. The four-day week costs 6% more in pay and should bring losses to 30%. 60% of leavers go within four months. Mentoring costs £350 per new chef and should cut early exits by 35%.
```calc
Cost of losses today: 180 × 48% × 5,200 = 449,280
Cost of the four-day week: 180 × 29,000 × 6% = 313,200
Saving from it: 180 × 18% × 5,200 = 168,480
Cost of mentoring: 180 × 48% × 350 = 30,240
Saving from mentoring: 180 × 48% × 60% × 35% × 5,200 ≈ 94,300
```
**Answer.** Not yet. Most of those who leave go before they settle in, so fix the first four months. Mentoring returns about three times its cost. Test the four-day week in three kitchens, since better food and fewer sick days may add value we have not counted.
**Trap.** Spreading an expensive fix over everyone when the problem sits with newcomers.

---

## U3. Moving a museum

**Prompt.** A museum must move 40,000 objects to a new building within 200 working days. Can it?
**Data on request.** Per day: 260 recorded, 180 packed by three crews, 900 transported, 240 unpacked. If asked whether objects are alike: 8% are fragile and take four times as long to pack.
```calc
Days to pack if all objects are alike: 40,000 ÷ 180 = 222
Work in standard objects: 40,000 × (92% + 8% × 4) = 49,600
Days to pack with three crews: 49,600 ÷ 180 = 276
Crews needed: 49,600 ÷ 200 ÷ 60 = 4.1
Days with five crews: 49,600 ÷ 300 = 165
Days to unpack at the same mix: 49,600 ÷ 240 = 207
```
**Answer.** Not with today's team. Packing needs five crews, and then unpacking becomes the limit at 207 days. Overlap the stages, start with fragile objects while there is time to spare, and move one packing crew to unpacking in the last third.
**Trap.** Fixing the first bottleneck and not checking what becomes the next one.

## U4. The court's old computer system

**Prompt.** A court system runs on 25-year-old software. Replace it for $18M, or build a modern layer on top for $5M plus $1.1M a year?
**Data on request.** 40% of similar replacements overrun, by about 60%. The layer would last around six years. Two people understand the old code, and both retire within five years.
```calc
Expected cost of replacing, $M: 18 × (1 + 40% × 60%) = 22.3
Six-year cost of the layer, $M: 5 + 6 × 1.1 = 11.6
Difference, $M: 22.3 − 11.6 = 10.7
```
**Answer.** Neither as offered. The layer is cheaper, but it leaves the court dependent on two people. Start with the layer and use it to replace the old system one function at a time, beginning with filing. Pay now to document the code while both experts are still there.
**Protect.** Hearings must never be cancelled because of the change.
**Trap.** Comparing costs only. The deciding fact is about people, and you have to ask for it.

## U5. AI notes for social workers

**Prompt.** A vendor says its AI note-taker saves social workers 45% of the time they spend on notes. The agency has 300 workers. Worth $310,000 a year?
**Data on request.** Notes take 7 hours a week. Checking the draft takes 1.1 hours. In a trial, 65% kept using it. 46 working weeks. A home visit takes 1.5 hours with travel.
```calc
Claimed hours a year: 300 × 7 × 45% × 46 = 43,470
Real saving per worker a week: 7 × 45% − 1.1 = 2.05
Real hours a year: 300 × 65% × 2.05 × 46 = 18,388.5
Extra visits possible: 18,388.5 ÷ 1.5 = 12,259
Cost per extra visit: 310,000 ÷ 12,259 = $25.29
```
**Answer.** Yes, if the hours become visits. The true saving is 42% of the claim. Agree in advance how the time will be used, or it will vanish into other paperwork. Require consent from families, a named person responsible for each record, and a monthly check of notes for errors.
**Trap.** Counting hours saved as money saved. No salary goes away.

---

## U6. Defibrillators

**Prompt.** A town has 60 defibrillators to place. Councillors want them spread evenly. Is that best?
**Data on request.** About 90 cardiac arrests a year happen in public. An even spread puts 34% of them within three minutes of a device. Placing by past incidents reaches 57%. 40% happen at night, when only 45% of buildings are open. Outdoor cabinets cost $900 each.
```calc
Even spread, allowing for closed doors: 34% × (60% + 40% × 45%) = 26.5%
By past incidents, indoors: 57% × (60% + 40% × 45%) = 44.5%
Extra people reached a year, even spread to incident-based: 90 × (44.5% − 26.5%) = 16.2
Extra people reached a year with outdoor cabinets: 90 × (57% − 44.5%) = 11.25
Cost of cabinets: 60 × 900 = 54,000
```
**Answer.** Place them by past incidents, in outdoor cabinets. A device behind a locked door does not count. Keep a few for remote villages where ambulances take longest, and explain the rule publicly.
**Trap.** Equal numbers per district. It feels fair and protects fewer people.

## U7. One kitchen, five charities

**Prompt.** Five charities could share a kitchen for $96,000 a year. They cannot agree how to split the cost. Help them.
**Data on request.** Separate kitchens would cost A $40,000, B $35,000, C $30,000, D $20,000, E $12,000. Splitting by hours used would charge E 25%.
```calc
Total if separate: 40 + 35 + 30 + 20 + 12 = 137
Total saving, $k: 137 − 96 = 41
E's share by hours, $k: 96 × 25% = 24
Share of separate cost everyone would pay: 96 ÷ 137 = 70%
E's share that way, $k: 12 × 96 ÷ 137 = 8.4
A's share that way, $k: 40 × 96 ÷ 137 = 28
```
**Answer.** Charge each about 70% of what it would pay alone. Everyone saves 30%, so nobody has a reason to leave. Splitting by hours looks neutral but asks E to pay double its own cost, and E would walk away. Deal with heavy use separately, through a booking rule for busy hours.
**Trap.** Looking for the "correct" accounting method. The test is whether every member is better off inside than outside.

---

## U8. Reading tutors

**Prompt.** A charity spent $312,000 tutoring 800 children. 65% reached the expected reading level. It reports "$600 per success". A donor asks if that is right.
**Data on request.** Among similar children without tutors, 48% reached the level. Another programme sends books home over the summer for $40 a child and raises the share by 3 points.
```calc
Children who reached the level: 800 × 65% = 520
Reported cost per success: 312,000 ÷ 520 = 600
Children who reached it because of tutoring: 800 × (65% − 48%) = 136
Cost per extra success: 312,000 ÷ 136 = 2,294
Books, cost per extra success: 40 ÷ 3% = 1,333
```
**Answer.** The honest figure is about $2,300, because 384 of the 520 would have got there anyway. Books cost less per extra success but change little for each child. Give books to everyone, and tutoring to the children furthest behind, where the gap between 65% and 48% is likely to be widest.
**Trap.** Choosing on cost per success alone, without asking how many children each programme can move.

---

## Measuring social impact

- **Ask "compared with what?"** Results without a comparison group describe children, not programmes.
- **Separate activity from result.** Meals served, people trained and books sent are activity.
- **Use cost per extra result,** and say how sure you are of the comparison.
- **Spread lasting investments** over the years they serve.
- **Check who benefits.** An average gain can hide a group that lost.
- **Prefer a phased start.** If you cannot reach everyone at once, choose the order by lottery and learn from the difference.
