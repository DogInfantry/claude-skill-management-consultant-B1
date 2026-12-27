# Guesstimate Drill Bank

Twenty-four estimates grouped by the method they train. Each has a prompt, a build with checked arithmetic, a sanity check, the assumption that moves the answer most, and a common slip.

All inputs are `[ILLUSTRATIVE]` assumptions chosen to be round and defensible. Swap in better ones when you have them. Technique catalogue: `guesstimation.md`. India numbers: `india-guesstimates-and-cases.md`.

## Contents
- [Choosing a method](#choosing-a-method)
- [Part A: Demand builds](#part-a-demand-builds) (A1-A6)
- [Part B: Stock and flow](#part-b-stock-and-flow) (B1-B5)
- [Part C: Capacity and bottlenecks](#part-c-capacity-and-bottlenecks) (C1-C6)
- [Part D: Two methods, one answer](#part-d-two-methods-one-answer) (D1-D4)
- [Part E: Physical estimates](#part-e-physical-estimates) (E1-E3)
- [Pre-answer checklist](#pre-answer-checklist)

## Choosing a method

| If the question is about... | Start from | Watch for |
|---|---|---|
| What people buy or use | The user base, then filters, then frequency | Filters applied twice |
| Things replaced or renewed | The stock in use ÷ lifetime | Quoting the stock when asked for the yearly flow |
| A site, a machine or a queue | The slowest step | Peak capacity treated as an all-day average |
| Anything you must defend | Two methods, compared | Two methods that share the same weak input |
| Space, weight or length | A formula | Units |

**Routine.** Fix the scope (who, what unit, what period). Say the method and why. Draw the split. Give each number a reason. Compute. Compare with something you know. Name the one input you would check first.

**Split only when the rate changes.** A split that uses the same rate on every branch adds arithmetic and no insight.

**How to use as a coach.** Read out the prompt only. Offer an input when asked for it. Score the scope question, the method, the arithmetic and the sanity check separately.

---

## Part A: Demand builds

### A1. Hearing aids sold per year in Canada
**Scope.** Devices, not people. Private and publicly funded sales.
**Build.** Users come from age-related hearing loss, so split by age.

```calc
Aged 65 and over: 40M × 19% = 7.6M
With loss that warrants a device: 7.6M × 35% = 2.66M
Who own one: 2.66M × 30% = 798,000
Younger users: 32.4M × 0.5% = 162,000
All users: 798,000 + 162,000 = 960,000
Devices in use at 1.8 each: 960,000 × 1.8 = 1,728,000
Replaced every 5 years: 1,728,000 ÷ 5 = 345,600
First-time users at 6% a year of users: 960,000 × 6% × 1.8 = 103,680
Sales per year: 345,600 + 103,680 ≈ 450,000
```

**Sanity check.** About 11 devices per 1,000 people a year. That is plausible for an ageing, partly subsidised market.
**Moves the answer most.** The share of people with hearing loss who own a device.
**Common slip.** Stopping at users. Most users wear two, and a five-year life turns stock into sales.

### A2. Wedding cakes ordered per year in the UK
**Scope.** Professionally made cakes for weddings and civil partnerships.

```calc
Ceremonies per year: 67M × 0.4% = 268,000
Hold a reception with a cake: 268,000 × 80% = 214,400
Order from a professional: 214,400 × 70% = 150,080
Value at £350 each: 150,080 × £350 = £52,528,000
```

**Sanity check.** About 2,900 cakes a week. Across several thousand specialist bakers and small bakeries, one or two each per week fits.
**Moves the answer most.** The marriage rate. Check it first because everything scales with it.
**Common slip.** Deriving weddings from "people aged 25 to 35". Second marriages and older couples are a large share, so use the marriage rate.

### A3. Paid dog-walking hours per week in Greater Sydney
**Scope.** Paid walks only. Daycare excluded.

```calc
Households: 5.4M ÷ 2.7 = 2M
Own a dog: 2M × 40% = 800,000
Ever pay for walks: 800,000 × 6% = 48,000
Walks per week: 48,000 × 2.5 = 120,000
Dog-hours at 45 minutes: 120,000 × 0.75 = 90,000
Walker-hours at 3 dogs per walk: 90,000 ÷ 3 = 30,000
Full-time walkers at 25 paid hours: 30,000 ÷ 25 = 1,200
```

**Sanity check.** 1,200 full-time equivalents is one walker per 670 dog-owning households. Reasonable for a big city.
**Moves the answer most.** The 6% who pay.
**Common slip.** Mixing dog-hours and walker-hours. State which one the client is asking for: revenue follows dogs, staffing follows walkers.

### A4. School uniform sets sold per year in Kenya
**Scope.** Primary and secondary pupils. One set is a shirt plus trousers, shorts or a skirt.

```calc
School-age children: 54M × 30% = 16.2M
Enrolled: 16.2M × 90% = 14.58M
In schools that require uniform: 14.58M × 95% = 13.851M
Sets bought new per pupil: 60% × 1.5 + 40% × 0.5 = 1.1
Sets per year: 13.851M × 1.1 ≈ 15.2M
```

**Sanity check.** Slightly above one set per child per year. Children outgrow clothes yearly, and hand-me-downs pull the figure down.
**Moves the answer most.** The share who buy new each year, which tracks household income.
**Common slip.** Using two sets for everyone. Low-income families buy one set and rely on siblings' clothes.

### A5. Reading glasses sold per year in Brazil
**Scope.** Ready-made and prescription pairs bought mainly for near vision.

```calc
Aged 45 and over: 215M × 36% = 77.4M
Need near-vision correction: 77.4M × 80% = 61.92M
Actually corrected: 61.92M × 65% = 40.248M
Use a dedicated reading pair: 40.248M × 60% = 24.1488M
Pairs per year at one every 2 years: 24.1488M ÷ 2 ≈ 12.1M
```

**Sanity check.** About 56 pairs per 1,000 people a year.
**Moves the answer most.** Replacement interval. Cheap ready-made pairs are lost or broken far sooner than prescription ones.
**Common slip.** Counting everyone who needs correction as a buyer. The gap between need and use is the market opportunity, so report both.

### A6. Private piano lessons given per week in Vienna
**Scope.** One-to-one lessons, in person, all ages, term time.

```calc
Children aged 6 to 18: 2M × 13% = 260,000
Learn an instrument privately: 260,000 × 18% = 46,800
Of these, piano: 46,800 × 35% = 16,380
Adults learning piano: 1.6M × 0.4% = 6,400
Lessons a week, children weekly, adults every 2 weeks: 16,380 + 6,400 ÷ 2 = 19,580
Teachers needed at 20 lessons each: 19,580 ÷ 20 = 979
```

**Sanity check.** Roughly 1,000 working piano teachers in a music-heavy city of two million is credible.
**Moves the answer most.** The 18% who learn privately.
**Common slip.** Counting school group lessons. They are a different market with a different payer.

---

## Part B: Stock and flow

### B1. Street-light lamps replaced per year in a city of 5 million
**Scope.** Public roads only. Count failures and planned swaps.

```calc
Road length at 2.4 km per 1,000 people: 5,000 × 2.4 = 12,000 km
Lit share: 12,000 × 85% = 10,200 km
Lamps at one every 35 m: 10,200 × 1,000 ÷ 35 ≈ 291,400
LED share: 291,400 × 60% = 174,840
Older lamps: 291,400 − 174,840 = 116,560
LED replaced every 15 years: 174,840 ÷ 15 = 11,656
Older lamps every 4 years: 116,560 ÷ 4 = 29,140
Lamps per year: 11,656 + 29,140 = 40,796
```

**Sanity check.** About 110 a day, or 10 to 15 crews. Fits a city this size.
**Insight.** The 40% of older lamps create 71% of the work. That is the case for finishing the LED conversion.
**Common slip.** Using one average lifetime. A blended life of 10.6 years gives 27,500 a year, a third too low, because the short-lived lamps dominate replacements.

### B2. Fire extinguishers serviced per year in Italy
**Scope.** Yearly inspections of units in workplaces, public buildings and shared residential areas.

```calc
Workplaces: 4.4M × 2.5 = 11M
Shared residential areas: 1.2M × 3 = 3.6M
Schools, hospitals and public buildings: 150,000 × 14 = 2.1M
Units in place: 11M + 3.6M + 2.1M = 16.7M
Serviced as required: 16.7M × 80% = 13.36M
Visits at 5 units each: 13.36M ÷ 5 = 2.672M
```

**Sanity check.** At 10 visits a day and 220 days, that needs about 1,200 technicians. Plausible for a regulated service.
**Moves the answer most.** Units per small workplace, since most firms are tiny.
**Common slip.** Dividing the stock by equipment life. The question is about servicing, which happens every year regardless of age.

### B3. Child car seats sold per year in France
**Scope.** New seats of all stages.

```calc
Births per year: 68M × 1% = 680,000
Households with a car: 680,000 × 85% = 578,000
Seats bought per child from birth to age 10: 578,000 × 2.4 = 1,387,200
Less hand-me-downs and second-hand at 25%: 1,387,200 × 75% = 1,040,400
Second-car and grandparent seats: 1,040,400 × 20% = 208,080
Seats per year: 1,040,400 + 208,080 ≈ 1.25M
```

**Sanity check.** About 1.8 new seats per birth, spread over ten years.
**Moves the answer most.** Seats per child, which depends on how families move between stages.
**Common slip.** Multiplying all children under 10 by seats per child. That is the stock. In a steady state, yearly births already equal the yearly flow of new users.

### B4. Books bought per year by Swedish public libraries
**Scope.** Physical books, municipal libraries.

```calc
Library branches: 290 × 3.8 = 1,102
Books held: 1,102 × 30,000 = 33.06M
Retired at 5% a year: 33.06M × 5% = 1.653M
Net growth at minus 1% a year: 33.06M × 1% = 330,600
Purchases: 1.653M − 330,600 ≈ 1.32M
Spend at 180 kronor each: 1.32M × 180 = 237.6M kronor
```

**Sanity check.** About 0.13 books per resident a year. In line with a well-funded system that is slowly shrinking its shelves.
**Insight.** In a shrinking stock, purchases are lower than retirements. Growth can be negative, and the formula still works.
**Common slip.** Assuming purchases equal retirements.

### B5. Bath towels bought per year by hotels in Dubai
**Scope.** Bath towels only, not hand or pool towels.

```calc
Rooms: 150,000 × 75% = 112,500 occupied
Towels in circulation at 3 sets of 2 per room: 150,000 × 6 = 900,000
Washes per year: 112,500 × 2 × 365 × 80% = 65.7M
Washes per towel in circulation: 65.7M ÷ 900,000 = 73
Life of 100 washes means purchases: 65.7M ÷ 100 = 657,000
Theft and damage at 8% of stock: 900,000 × 8% = 72,000
Towels per year: 657,000 + 72,000 = 729,000
```

**Sanity check.** 4.9 towels per room per year, so the stock turns over in about 15 months.
**Moves the answer most.** Washes per towel life. A better fabric that lasts 130 washes cuts purchases by about a fifth.
**Common slip.** Choosing a lifetime in years. Towels wear out by washes, so occupancy drives demand.

---

## Part C: Capacity and bottlenecks

### C1. People one escalator can carry in the busiest hour
**Scope.** A metro escalator, one metre wide, going up.

```calc
Steps passing per second: 0.65 ÷ 0.4 = 1.625
Theoretical at 2 people per step: 1.625 × 2 × 3,600 = 11,700
Real loading at 55%: 11,700 × 55% = 6,435
Trains it can clear at 800 people alighting: 6,435 ÷ 800 ≈ 8
```

**Sanity check.** Design guides quote a similar gap between theoretical and practical flow, because people leave space.
**Insight.** If trains arrive every five minutes (12 an hour), one escalator cannot clear the platform. The crowding is a platform problem, not a train problem.
**Common slip.** Reporting the theoretical figure.

### C2. Cars washed per day at one automatic tunnel
**Scope.** One tunnel, open 12 hours, suburban site.

```calc
Tunnel limit at one car every 40 seconds: 3,600 ÷ 40 = 90
Payment lane limit at 50 seconds, 1 lane: 3,600 ÷ 50 = 72
Peak hours at the payment limit: 4 × 72 = 288
Off-peak at 35% of the limit: 8 × 72 × 35% = 201.6
Fair-weather day: 288 + 201.6 ≈ 490
Average with a third of days wet at 30% volume: 490 × (67% + 33% × 30%) ≈ 377
```

**Insight.** The till is the bottleneck, not the tunnel. A second payment lane costs little and lifts the peak limit from 72 to 90 an hour.
**Moves the answer most.** Weather. Quote a fair-weather day and an average day.
**Common slip.** Multiplying the tunnel's top speed by 12 hours.

### C3. Blood donations collected per day by one mobile unit
**Scope.** One vehicle with four donor beds, visiting offices and town halls.

```calc
Collecting hours after travel and set-up: 9 − 3 = 6
Bed limit at 20 minutes per donor: 4 × 6 × 3 = 72
Screening limit with 2 nurses at 12 minutes: 2 × 6 × 5 = 60
Turned away at screening: 60 × 12% = 7.2
Donors who give: 60 − 7.2 = 52.8
With 85% of slots filled: 52.8 × 85% ≈ 45
```

**Insight.** Screening limits the day, so a third nurse adds more than a fifth bed.
**Sanity check.** 45 a day over 220 days is about 9,900 donations a year per vehicle.
**Common slip.** Applying the 12% rejection to the beds. Rejected donors use screening time but never reach a bed.

### C4. Containers handled per day at a berth with three cranes
**Scope.** Container moves, loading plus unloading.

```calc
Moves an hour, three cranes: 3 × 28 = 84
Hours worked while a ship is alongside: 24 × 90% = 21.6
Moves on a full working day: 84 × 21.6 = 1,814.4
Berth occupied: 1,814.4 × 65% ≈ 1,180
Yard check at 45 trucks an hour for 20 hours: 45 × 20 = 900
```

**Insight.** The gate clears 900 containers a day against 1,180 over the quay. The yard fills up unless some boxes leave by rail or transship.
**Common slip.** Stopping at the cranes. The port's output is set by the slowest of quay, yard and gate.

### C5. Loaves baked per night in a supermarket bakery
**Scope.** One store, one oven, baking from raw dough.

```calc
Oven loads between 2 am and 7 am: 5 × 60 ÷ 50 = 6
Loaves per load: 6 × 40 = 240
Prover limit at 90 minutes for 100 loaves: 100 × 6 × 60 ÷ 90 = 400
Loaves the baker can shape at 45 an hour for 4 hours: 45 × 4 = 180
```

**Answer.** About 180 loaves. Labour is the limit, not the oven at 240.
**Insight.** Part-baked dough removes the shaping step and raises output by a third with no new equipment.
**Common slip.** Assuming the most visible machine is the constraint.

### C6. Vehicles carried per day on an island ferry
**Scope.** Two ships, one route, summer timetable.

```calc
Round trip: 55 × 2 + 25 × 2 = 160 minutes
Round trips per ship in 16 hours: 16 × 60 ÷ 160 = 6
One-way sailings: 2 × 6 × 2 = 24
Car spaces: 24 × 70 = 1,680
Average fill, full in one direction and 45% in the other: (100% + 45%) ÷ 2 = 72.5%
Vehicles per day: 1,680 × 72.5% = 1,218
```

**Insight.** Traffic is one-directional at weekends, so published "72% full" hides sailings that turn cars away.
**Moves the answer most.** Turnaround time in port. Cutting it from 25 to 10 minutes makes the round trip 130 minutes and allows a seventh trip per ship.
**Common slip.** Counting round trips as sailings, which halves the answer.

---

## Part D: Two methods, one answer

### D1. Annual visitors to a city aquarium
**Demand method.**

```calc
Residents within an hour: 3M × 14% = 420,000
Tourists: 5M × 6% = 300,000
School visits: 400,000 × 10% = 40,000
Demand estimate: 420,000 + 300,000 + 40,000 = 760,000
```

**Capacity method.**

```calc
People inside at once: 4,500 m² ÷ 3 = 1,500
Turns in 9 hours at a 2-hour visit: 9 ÷ 2 = 4.5
Full day: 1,500 × 4.5 = 6,750
Average day at 30% of full: 6,750 × 30% = 2,025
Capacity estimate: 2,025 × 355 = 718,875
```

**Reconcile.** The two differ by about 6%, so 720,000 to 760,000 is a fair range. The inputs are independent: one uses population, the other floor space.
**Insight.** The average day is only 30% full, so growth comes from weekdays and winter, not from a bigger building.
**Common slip.** Tuning the second method until it matches. If they disagree, say which input you doubt.

### D2. Veterinary clinics in a metro area of 4 million
**Demand method.**

```calc
Households: 4M ÷ 2.5 = 1.6M
Pets seen by vets: 1.6M × 50% × 1.4 = 1.12M
Visits per year: 1.12M × 1.8 = 2.016M
Visits per clinic at 2.5 vets, 14 a day, 280 days: 2.5 × 14 × 280 = 9,800
Clinics: 2.016M ÷ 9,800 ≈ 206
```

**Ratio method.**

```calc
Residents per clinic seen in one known district: 90,000 ÷ 5 = 18,000
Clinics: 4M ÷ 18,000 ≈ 222
```

**Reconcile.** About 210. The ratio method is quick but inherits the sample district's income level.
**Common slip.** Using one wealthy district as the sample. Pet ownership and spending both rise with income.

### D3. Monthly revenue of a 20-washer laundrette
**Usage method.**

```calc
Washes a day, all machines: 20 × 4 = 80
Wash revenue: 80 × 30 × $4.50 = $10,800
Drying at 70% of washes: 80 × 30 × 70% × $2.50 = $4,200
Revenue: $10,800 + $4,200 = $15,000
```

**Catchment method.**

```calc
Households without a machine nearby: 6,000 × 18% = 1,080
Share captured: 1,080 × 45% = 486
Loads a month: 486 × 5 = 2,430
Revenue at $6.25 per load, wash plus typical drying: 2,430 × $6.25 = $15,187.50
```

**Reconcile.** Both land near $15,000 a month.
**Insight.** The usage method tells you how busy it is. The catchment method tells you why, and what happens when new flats come with their own washers.
**Common slip.** Assuming machines run back to back. Four washes a day is typical because demand bunches at weekends.

### D4. School lunches served per day in Finland
**Enrolment method.**

```calc
Pupils aged 7 to 18: 5.6M × 13% = 728,000
Present on a given day: 728,000 × 94% = 684,320
Eat the school meal: 684,320 × 90% = 615,888
```

**Budget method.**

```calc
Yearly catering budget per pupil: €560 ÷ 187 ≈ €3 per meal
Total budget: €345M ÷ 187 ≈ €1.845M a day
Meals: €1.845M ÷ €3 = 615,000
```

**Reconcile.** About 615,000 meals a day.
**Common slip.** Treating the budget method as independent proof. The per-pupil budget was itself divided by pupils, so agreement here is weak evidence. Say so.

---

## Part E: Physical estimates

### E1. Paint for lane markings on 100 km of motorway
**Scope.** Dual carriageway, three lanes each way, one coat.

```calc
Solid edge lines: 4 × 100,000 = 400,000 m
Dashed lane lines, one third painted: 4 × 100,000 ÷ 3 ≈ 133,300 m
Painted area at 15 cm wide: (400,000 + 133,300) × 0.15 ≈ 80,000 m²
Volume at 0.4 mm wet thickness: 80,000 × 0.0004 = 32 m³
Litres: 32 × 1,000 = 32,000
```

**Sanity check.** 320 litres per kilometre, or one tanker for the whole stretch.
**Common slip.** Treating dashed lines as solid, which overstates the total by half.

### E2. Paperback books in a 40-foot shipping container

```calc
Usable volume: 12 × 2.35 × 2.39 ≈ 67.4 m³
Packed at 85%: 67.4 × 85% = 57.29 m³
Volume of one book: 0.20 × 0.13 × 0.025 = 0.00065 m³
Books by volume: 57.29 ÷ 0.00065 ≈ 88,100
Weight at 0.35 kg each: 88,100 × 0.35 = 30,835 kg
Books by weight at a 26,000 kg limit: 26,000 ÷ 0.35 ≈ 74,300
```

**Answer.** About 74,000. Weight is the limit, not space.
**Common slip.** Ignoring weight. Paper is dense. For pillows, volume would decide.

### E3. Weight of snow on a stadium roof after a storm

```calc
Roof area: 180 × 140 × 80% = 20,160 m²
Volume at 30 cm depth: 20,160 × 0.3 = 6,048 m³
Fresh snow at 100 kg per m³: 6,048 × 100 ÷ 1,000 = 604.8 tonnes
After rain at 300 kg per m³: 6,048 × 300 ÷ 1,000 = 1,814.4 tonnes
Load per square metre when wet: 0.3 × 300 = 90 kg
```

**Insight.** Rain on snow triples the load without adding depth. Operators should watch density, not just centimetres.
**Common slip.** Using the density of water, which overstates fresh snow tenfold.

---

## Pre-answer checklist

1. Is this a stock or a yearly flow, and which was asked for?
2. Does each split add up to 100%, with no group counted twice?
3. Has any filter been applied both to the base and to the rate?
4. For a site or machine, have you checked every step, or only the obvious one?
5. Do the units cancel?
6. Does the answer per person, per day or per site sound possible?
7. Which single input would you check first, and how far would the answer move?
