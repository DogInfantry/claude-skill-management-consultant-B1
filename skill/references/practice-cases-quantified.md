# Practice Cases: Quantified

Twelve longer cases where the numbers change the answer. Use them for client-style problem solving or for a 30-minute mock.

All figures are `[ILLUSTRATIVE]`. Every calculation is machine-checked, so you can trust the arithmetic and argue about the assumptions. Shorter drills: `case-bank-worked.md`. Mock-interview format with held-back data: `case-bank-interview-classics.md`.

## Contents
| # | Case | Type | Skill it trains |
|---|---|---|---|
| 1 | [Greenhouse tomatoes](#case-1-greenhouse-tomatoes) | Profitability | Finding the one line that matters |
| 2 | [Bidding for a bus contract](#case-2-bidding-for-a-bus-contract) | Pricing | Turning quality into price |
| 3 | [Adhesives and the small customer](#case-3-adhesives-and-the-small-customer) | Profitability | Cost to serve |
| 4 | [Climbing gyms](#case-4-climbing-gyms) | Investment | Funding a roll-out |
| 5 | [Online language lessons](#case-5-online-language-lessons) | Growth | Average versus marginal customer |
| 6 | [Snow or chairlift](#case-6-snow-or-chairlift) | Investment | Comparing projects, break-even inputs |
| 7 | [Paper-cup lining](#case-7-paper-cup-lining) | Make or buy | Options and obsolescence |
| 8 | [Closing branches](#case-8-closing-branches) | Restructuring | Lost revenue and fairness |
| 9 | [Crop insurance](#case-9-crop-insurance) | Profitability | Adverse selection |
| 10 | [Infusion pumps](#case-10-infusion-pumps) | Operations | Questioning the quantity |
| 11 | [Gin for Japan](#case-11-gin-for-japan) | Market entry | Working back from the shelf price |
| 12 | [Too many table legs](#case-12-too-many-table-legs) | Complexity | Which costs really go away |

---

## Case 1: Greenhouse tomatoes

**Prompt.** A grower with 20 hectares of heated greenhouses has seen yearly profit fall by about €1.2M. Prices rose slightly. What happened, and what should it do?

**Data, per hectare**

| | Two years ago | Now |
|---|---|---|
| Yield, tonnes | 520 | 505 |
| Price per tonne | €1,020 | €1,050 |
| Energy | €62,000 | €118,000 |
| Labour | €95,000 | €101,000 |
| Other costs | €210,000 | €210,000 |

**Structure.** Profit per hectare = yield × price − energy − labour − other. Size each change, then work only on the large ones.

**Numbers**
```calc
Revenue then: 520 × €1,020 = €530,400
Revenue now: 505 × €1,050 = €530,250
Profit then: 530,400 − 62,000 − 95,000 − 210,000 = 163,400
Profit now: 530,250 − 118,000 − 101,000 − 210,000 = 101,250
Change on 20 hectares: 20 × (101,250 − 163,400) = −1,243,000
Share explained by energy: 56,000 ÷ 62,150 = 90%
```

**Options**
```calc
Thermal screens at €90,000 save 24% of energy: 118,000 × 24% = 28,320
Payback in years: 90,000 ÷ 28,320 = 3.2
Planting 4 weeks later saves 30% of energy: 118,000 × 30% = 35,400
But loses 6% of revenue: 530,250 × 6% = 31,815
Net gain from later planting: 35,400 − 31,815 = 3,585
```

**Recommendation.** Fit thermal screens. Add an energy clause to supermarket contracts so part of the next price spike is shared. Leave the planting calendar alone, since the gain is too small for the risk of losing shelf space.

**Sensitivity.** If energy falls back to €62,000, screens save €14,880 and pay back in six years. They are still worth having, but no longer urgent.

**Coaching notes**
- Strong: spots that yield and price cancel out, and says so in one sentence.
- Weak: spends five minutes on yield because the prompt is about farming.

---

## Case 2: Bidding for a bus contract

**Prompt.** A regional bus operator is bidding for a six-year contract: 3.2M km a year. Bids score 60 points for price and 40 for quality. What should it bid?

**Data**
- 145,000 driver hours at €29. Energy €0.42 per km. Maintenance €0.21 per km.
- 50 buses at €31,000 a year each. Depot and overhead €0.9M.
- Penalties usually cost 1.2% of revenue.
- The lowest bid gets 60 price points. Others get 60 × lowest ÷ own price.
- The likely rival bids €2.80 per km. The client expects to score 3 points higher on quality.

**Structure.** Cost floor, then the highest price that still wins, then the margin and risk between the two.

**Numbers**
```calc
Drivers: 145,000 × €29 = €4,205,000
Energy and maintenance: 3.2M × (0.42 + 0.21) = 2,016,000
Buses and depot: 50 × 31,000 + 900,000 = 2,450,000
Total cost: 4,205,000 + 2,016,000 + 2,450,000 = 8,671,000
Cost per km: 8,671,000 ÷ 3,200,000 = 2.71
Price that ties with a 3-point quality lead: 60 × 2.80 ÷ 57 = 2.95
Revenue at €2.90: 3.2M × 2.90 = 9,280,000
Profit after penalties: 9,280,000 × 98.8% − 8,671,000 = 497,640
Margin: 497,640 ÷ 9,280,000 = 5.4%
```

**Recommendation.** Bid €2.90. It sits €0.05 below the tie price and earns about 5%. Below about €2.74 the contract loses money after penalties.

**Sensitivity.** Driver pay is 48% of cost. A 3% yearly pay rise without an index clause removes the margin by year 5, so ask for indexation before discussing price.

**Coaching notes**
- Strong: converts quality points into cents per kilometre.
- Weak: adds a standard margin to cost and stops.
- Push: "What if the rival bids €2.60?" Our tie price falls to about €2.74, which is break-even. Let them win.

---

## Case 3: Adhesives and the small customer

**Prompt.** An industrial adhesives maker has 400 customers and sales of $90M, up 6% in two years. Operating profit has slipped from $10.5M to $9M over the same period. The sales director wants to win more small customers, because they pay the highest prices. The chief executive has promised the board $12M a year within twelve months. Where should the extra $3M come from?

**Data**

| Group | Customers now | Sales, two years ago → now | Gross margin, two years ago → now | Cost to serve, % of sales | Orders a year, now |
|---|---|---|---|---|---|
| Large | 40 | $51.0M → $54.0M | 31% → 29% | 9% | 11,850 |
| Medium | 120 | $28.9M → $27.0M | 40% → 40% | 14% | 9,220 |
| Small | 240, up from 130 | $5.0M → $9.0M | 47% → 47% | 61% | 13,390, up from 7,440 |

- **Other overhead.** $7.5M → $7.6M.
- **Cost of an order.** $410. $185 of it (freight, packaging, agency staff) goes at once when an order goes. $145 (permanent staff) goes within the year, but only if roles are cut. $80 (rent, systems) stays for the year.
- **Online ordering.** An order costs $120. The system costs $0.4M a year. In a test, 55% of small orders moved in the first year. With a $300 minimum, another 15% were combined into larger ones, with no sales lost.
- **Distributor.** Would take all small customers for 20% of sales. Setting it up takes nine months.
- **Large customers.** Raw material costs rose enough to justify a 4% price rise. Contracts let the client pass this on. Sales staff did not use the clause for 18 customers, worth $24M of sales.
- **Medium customers.** Sales fell because the sales team is paid for new accounts and stopped visiting. Winning back half is realistic within a year.

**Structure.** Bridge the $1.5M fall by group: gross margin, cost to serve, overhead. Then what drives each move. Then what can be delivered in twelve months, counting only costs that really go.

**Numbers**
```calc
Gross margin then, $M: 51.0 × 31% + 28.9 × 40% + 5.0 × 47% = 29.72
Gross margin now, $M: 54 × 29% + 27 × 40% + 9 × 47% = 30.69
Cost to serve then, $M: 51.0 × 9% + 28.9 × 14% + 7,440 × 410 ÷ 1M = 11.69
Cost to serve now, $M: 54 × 9% + 27 × 14% + 13,390 × 410 ÷ 1M = 14.13
Change in profit, $M: (30.69 − 29.72) − (14.13 − 11.69) − (7.6 − 7.5) = −1.57
Small customers today, $M: 9 × (47% − 61%) = −1.26
Saving if every small order moved and every cost went, $M: 13,390 × (410 − 120) ÷ 1M = 3.88
Saving from orders that move, $M: 13,390 × 55% × (410 − 80 − 120) ÷ 1M = 1.55
Saving from orders that are combined, $M: 13,390 × 15% × (410 − 80) ÷ 1M = 0.66
Online ordering after its own cost, $M: 1.55 + 0.66 − 0.4 = 1.81
Passing on raw material costs, $M: 24 × 4% = 0.96
Medium customers won back, $M: (28.9 − 27.0) ÷ 2 × (40% − 14%) = 0.25
Total in the first year, $M: 1.81 + 0.96 + 0.25 = 3.02
```

**Bring out before the close**
- Which costs remain when an order goes? If they bank $3.88M, ask what the warehouse landlord will charge next month.
- What happened to the large customers' margin? If they look only at small customers, ask what else moved in two years.
- Why did medium customers buy less? If they skip it, ask who has visited them this year.

**Late change.** After their first plan, say: "The resin supplier has just raised prices. It costs us $1.1M a year from next quarter, 60% of it on products for large customers."
```calc
Covered by the contract clause, $M: 1.1 × 60% = 0.66
Left to recover, $M: 1.1 − 0.66 = 0.44
List price rise needed on medium and small: 0.44 ÷ (27 + 9) = 1.2%
```
The clause needs 60 days' notice, so the letters go out this week. Without the clause, the plan misses by more than $1M.

**Recommendation.** Three moves, in this order. Use the contract clause with all large customers now, including for the new resin price. Move small customers to online ordering with a $300 minimum, and cut the order-desk roles as orders move. Pay the sales team for margin after cost to serve, so that medium customers get visited. That gives just over $3M with no cushion, so tell the board what could break it: fewer than 55% of orders moving, or roles kept. The distributor is the fallback, but it would take nine of the twelve months.

**Coaching notes**
- Strong: notices that cost follows orders, not sales, so the fix is order size or order cost.
- Strong: separates a saving on paper from a cost that leaves the building.
- Weak: "Drop the small customers." That gives up $4.2M of gross margin and saves only part of the cost.
- Push: "The sales director says you are punishing growth." Small customers can grow online, at $120 an order.

---

## Case 4: Climbing gyms

**Prompt.** A chain with 8 mature climbing gyms and $9M in cash wants to open 6 a year. Every mature gym is profitable. Can it afford the plan?

**Data**
- A gym costs $1.4M to open. Fixed costs $560,000 a year.
- Members: 500 in year 1, 900 in year 2, 1,150 from year 3. Fee $72 a month. Variable cost 12%.
- Head office costs $1.3M a year.

**Structure.** One gym over time, then the chain's cash each year, then the fastest pace that never runs out.

**Numbers, one gym**
```calc
Year 1: 500 × 72 × 12 × 88% − 560,000 = −179,840
Year 2: 900 × 72 × 12 × 88% − 560,000 = 124,288
Year 3 onward: 1,150 × 72 × 12 × 88% − 560,000 = 314,368
Peak cash per gym: 1,400,000 + 179,840 = 1,579,840
Payback in years: 3 + (1,579,840 − 124,288 − 314,368) ÷ 314,368 = 6.6
```

**Numbers, chain cash in $M**
```calc
Existing gyms less head office: 8 × 0.3144 − 1.3 = 1.215
Six a year, end of year 1: 9 + 1.215 − 6 × 1.58 = 0.735
Six a year, end of year 2: 0.735 + 1.215 + 6 × 0.124 − 6 × 1.58 = −6.786
Three a year, end of year 1: 9 + 1.215 − 3 × 1.58 = 5.475
Three a year, end of year 2: 5.475 + 1.215 + 3 × 0.124 − 3 × 1.58 = 2.322
Three a year, end of year 3: 2.322 + 1.215 + 3 × 0.314 + 3 × 0.124 − 3 × 1.58 = 0.111
```

**Recommendation.** No. At six a year the cash runs out in year 2. Three a year is the limit without outside money, and it leaves nothing spare by year 3. Open two in year 1, prove the ramp, then raise money for faster growth.

**Coaching notes**
- Strong: separates "is a gym a good investment" (yes, slowly) from "can we fund this pace" (no).
- Weak: quotes the mature-gym profit as if a new gym earned it from day one.

---

## Case 5: Online language lessons

**Prompt.** An online tutoring firm earns three times what it spends to win a customer. Investors want marketing doubled. Should it?

**Data**
- $24 a lesson. Tutors get 62%, payment fees are 3%. Customers take 3.2 lessons a month.
- 9% of customers leave each month. Marketing spend per new customer, across all customers, is $95.
- 60% of new customers arrive without marketing, through referrals. Customers won by adverts leave at 14% a month.

**Structure.** Value of an average customer. Then split by channel, because extra spending buys only the paid kind.

**Numbers**
```calc
Contribution a month: 24 × 35% × 3.2 = 26.88
Average customer value: 26.88 ÷ 9% = 298.67
Average ratio: 298.67 ÷ 95 = 3.1
Real cost of a paid customer: 95 ÷ 40% = 237.5
Value of a paid customer: 26.88 ÷ 14% = 192
Paid ratio: 192 ÷ 237.5 = 0.81
Monthly loss rate at which paid customers break even: 26.88 ÷ 237.5 = 11.3%
```

**Recommendation.** No. Each advertised customer loses about $45. The healthy average comes from referrals. Pay for referrals instead, and fix the first month for paid customers. Resume adverts once their monthly loss rate is well under 11%.

**Coaching notes**
- Strong: asks "is the next customer like the average customer?" without being told.
- Weak: recommends doubling because three is a well-known benchmark.

---

## Case 6: Snow or chairlift

**Prompt.** A ski resort can afford one project: snowmaking for €8M or a faster chairlift for €11M. Which?

**Data**
- 120-day season, 14 days lost to poor snow. A normal day earns €210,000 with a 70% contribution margin.
- Snowmaking would save 10 of the 14 days and cost €450,000 a year to run.
- The chairlift would let in 900 more skiers on each of 25 peak days, at €58 each. It costs €200,000 a year.
- If asked about a smaller version: lower slopes only costs 60% as much, saves 8 days and costs €320,000 a year to run.
- Use 15 years at 8%. The present value of €1 a year is €8.559.

**Structure.** Yearly cash from each, value today, the input each depends on, and any smaller version.

**Numbers**
```calc
Snowmaking cash a year: 10 × 210,000 × 70% − 450,000 = 1,020,000
Snowmaking value, €M: 1.02 × 8.559 − 8 = 0.73
Chairlift cash a year: 25 × 900 × 58 × 70% − 200,000 = 713,500
Chairlift value, €M: 0.7135 × 8.559 − 11 = −4.89
Days that must be saved to break even: (8 ÷ 8.559 + 0.45) ÷ 0.147 = 9.4
Lower slopes only, 60% of cost, 8 days saved: (8 × 0.147 − 0.32) × 8.559 − 4.8 = 2.53
```

**Recommendation.** Snowmaking on the lower slopes only, for €4.8M. The full project works only if it saves at least 9.4 of the promised 10 days. The smaller one has room for error.

**Sensitivity.** Snowmaking needs cold nights. If warm spells grow, days saved fall just as more are needed. Ask for ten years of night temperatures before signing.

**Coaching notes**
- Strong: turns "is it worth it" into "how many days must it save".
- Strong: invents the smaller option.
- Weak: picks by payback alone, without checking how thin the margin is.

---

## Case 7: Paper-cup lining

**Prompt.** A paper-cup maker buys the waterproof lining it applies to 600M cups a year. Engineers propose making it in-house. Should it?

**Data**
- Bought: €2.10 per 1,000 cups. Made: €1.25 per 1,000, plus €260,000 a year for staff.
- Equipment €2.4M, ten-year life.
- Volume could reach 900M cups.
- If asked about regulation: a ban on this type of lining is likely in about four years. The equipment cannot run the replacement.

**Structure.** Yearly saving, payback at today's and future volume, what could make the equipment useless, and what the option is worth in a negotiation.

**Numbers**
```calc
Saving at 600M cups: 600,000 × (2.10 − 1.25) − 260,000 = 250,000
Payback in years: 2,400,000 ÷ 250,000 = 9.6
Saving at 900M cups: 900,000 × 0.85 − 260,000 = 505,000
Payback at 900M: 2,400,000 ÷ 505,000 = 4.8
Supplier price cut of 15 cents: 600,000 × 0.15 = 90,000
```

**Recommendation.** Do not build. Even at 900M cups the payback is longer than the lining's likely legal life. Use the costed plan to ask the supplier for 15 cents off and first access to the replacement lining.

**Coaching notes**
- Strong: asks what could change during the payback period.
- Weak: approves on unit cost, €1.25 against €2.10, and ignores fixed cost.

---

## Case 8: Closing branches

**Prompt.** A credit union wants to close its 6 smallest branches out of 22. What would it gain, and what should it worry about?

**Data for the 6 branches**
- Cost $640,000 each a year. 22% of that would reappear as phone, online and other-branch cost.
- Deposits $210M, earning a 2.4% margin. Loans $90M, earning 3.1%.
- Expect 12% of the business to leave. One-off cost $2.7M.
- If asked about members: at one branch, 44% have no online access and the next branch is 40 km away.

**Structure.** Net savings, lost income, one-off cost, break-even loss of business, then members who cannot switch.

**Numbers**
```calc
Net savings: 6 × 640,000 × 78% = 2,995,200
Lost deposit income: 210M × 12% × 2.4% = 604,800
Lost loan income: 90M × 12% × 3.1% = 334,800
Yearly gain: 2,995,200 − 604,800 − 334,800 = 2,055,600
Payback in years: 2.7M ÷ 2,055,600 = 1.3
Share of business that could leave before it stops paying: 2,995,200 ÷ (210M × 2.4% + 90M × 3.1%) = 38%
```

**Recommendation.** Close five. Keep the sixth open two days a week, perhaps shared with a post office. The numbers are strong enough to absorb that, and a member-owned lender cannot leave a town without service.

**Coaching notes**
- Strong: finds that the financial case is safe up to 38%, then spends the remaining time on people.
- Weak: books the full $3.84M as savings.

---

## Case 9: Crop insurance

**Prompt.** A crop insurer collects $140M a year in premiums and pays out more than it earns: claims and expenses come to 103% of premiums, up from 97% three years ago. The owners want that figure below 95% within two years. The actuaries propose raising all prices by 8%. Is that the right move, and if not, what is?

**Data**

| Group | Premiums | Claims |
|---|---|---|
| Region A | $80M | $46M |
| Region B, irrigated farms | $20M | $10M |
| Region B, rain-fed farms | $40M | $48M |

- **Expenses.** $40.6M, mostly fixed.
- **Prices.** In Region B every farm pays the same rate per hectare. The regulator allows rises of up to 15% a year for any group. Cuts are free.
- **Who is leaving.** Irrigated farms in Region B were 60% of its premiums three years ago and are a third now. A rival charges them less.
- **Response to price.** With a flat 8% rise, about 35% of irrigated farms would leave. If irrigated prices fell 15%, 20% more would join in the first year and 40% by the second. If rain-fed prices rose 15% a year, 10% would leave in the first year and 20% by the second.
- **Claims checks.** In Region A, local agents who sell the policies also assess the losses. Where independent assessors were tried, claims were 8% lower. Using them everywhere costs $1.0M a year.
- **Farms that leave** have average claims for their group.

**Structure.** Claims as a share of premiums by group. Who pays for whom, and what each group does if prices change. What else drives claims. Then the total after one and two years, within the 15% cap.

**Numbers**
```calc
Today: (104 + 40.6) ÷ 140 = 103.3%
Region B irrigated, claims to premiums: 10 ÷ 20 = 50%
Region B rain-fed, claims to premiums: 48 ÷ 40 = 120%
Flat 8%, premiums: (80 + 20 × 65% + 40) × 1.08 = 143.64
Flat 8%, claims: 46 + 10 × 65% + 48 = 100.5
Flat 8%, total: (100.5 + 40.6) ÷ 143.64 = 98.2%
Independent assessors, net saving: 46 × 8% − 1.0 = 2.68
Year one, premiums: 80 + 20 × 85% × 1.2 + 40 × 1.15 × 90% = 141.8
Year one, claims: 46 × 92% + 10 × 1.2 + 48 × 90% = 97.52
Year one, total: (97.52 + 41.6) ÷ 141.8 = 98.1%
Year two, premiums: 80 + 20 × 85% × 1.4 + 40 × 1.15^2 × 80% = 146.12
Year two, claims: 46 × 92% + 10 × 1.4 + 48 × 80% = 94.72
Year two, total: (94.72 + 41.6) ÷ 146.12 = 93.3%
Year two without the assessors: (98.4 + 40.6) ÷ 146.12 = 95.1%
```

**Bring out before the close**
- Who is leaving, and why? If they test only the actuaries' sum, ask which farms would sign again at 8% more.
- Is price the only problem? If Region A has not come up, ask who decides what a hailstorm cost.

**Late change.** After their first plan, say: "The reinsurer now wants an extra $4M a year, unless rain-fed farms are at most 25% of our premiums."
```calc
Rain-fed share in year two: 42.32 ÷ 146.12 = 29.0%
If the insurer pays the $4M: (94.72 + 41.6 + 4) ÷ 146.12 = 96.0%
Rain-fed premiums at the 25% limit: (80 + 23.8) ÷ 3 = 34.6
Claims on them: 38.4 × 34.6 ÷ 42.32 = 31.4
Total if rain-fed is cut back: (46 × 92% + 14 + 31.4 + 41.6) ÷ (80 + 23.8 + 34.6) = 93.4%
```
Paying misses the goal. Writing fewer rain-fed policies keeps it, and costs almost nothing in the ratio.

**Recommendation.** No to the flat rise. It gives 98% at best and drives out the irrigated farms that pay for everyone else. Price Region B by irrigation: cut irrigated farms by 15% now and raise rain-fed by 15% in each of two years. Move Region A to independent assessors, which is the difference between 95.1% and 93.3%. Limit new rain-fed policies so that the group falls to a quarter of premiums by year two, and say early who will lose cover. Tell the owners that year one only reaches about 98%.

**Coaching notes**
- Strong: explains why a uniform rise makes the group of customers riskier.
- Strong: finds that price alone just misses the goal, and looks for a second lever.
- Push: "Rain-fed farmers are the ones who need us." Offer a smaller cover at the same price, or a discount for drought-resistant seed, and show what each costs.

---

## Case 10: Infusion pumps

**Prompt.** A hospital group must replace 1,800 infusion pumps. Finance asks whether to buy or lease. What do you advise?

**Data**
- Buy: $3,200, eight-year life, 7% a year for maintenance. Lease: $58 a month, all included.
- The most pumps ever in use at once is 1,240. Nurses say they can never find one.
- Location tags cost $120 per pump a year. Short-term rental costs $95 a month.
- For nine months of the year, 990 is the peak.

**Structure.** First ask how many are needed. Then compare buying, leasing and a mix.

**Numbers**
```calc
Buy 1,800, cost a year: 1,800 × (3,200 ÷ 8 + 3,200 × 7%) = 1,123,200
Lease 1,800: 1,800 × 58 × 12 = 1,252,800
Pumps needed with tags and 10% spare: 1,240 ÷ 90% ≈ 1,378
Buy 1,378 with tags: 1,378 × (400 + 224 + 120) = 1,025,232
Own 1,100 with tags: 1,100 × 744 = 818,400
Rent 278 for 3 months: 278 × 3 × 95 = 79,230
Mixed total: 818,400 + 79,230 = 897,630
Saving against buying 1,800: 1,123,200 − 897,630 = 225,570
```

**Recommendation.** Own 1,100 tagged pumps and rent for the winter peak. This saves about 20% and fixes the nurses' problem, which a bigger fleet did not.

**Coaching notes**
- Strong: challenges the 1,800 before comparing finance options.
- Strong: sees that staff hoard pumps because they cannot find them, which creates the shortage.
- Weak: answers the question as asked. Buying beats leasing by 10%, and both are wrong.

---

## Case 11: Gin for Japan

**Prompt.** A British craft distillery sells gin at £9.50 a bottle to distributors at home. It is considering Japan. Is it worth it?

**Data**
- Freight £0.80 and liquor tax £1.10 a bottle. Importer adds 25%, wholesaler adds 15%. Retailer keeps 30% of its price before 10% consumption tax.
- Similar premium gins sell for about £32 on the shelf.
- Production cost £6.20. Promotion £110,000 a year.
- Premium gin sales in Japan: 1.6M bottles. A 1.5% share is realistic by year 3.

**Structure.** Shelf price from today's price, highest possible price working back from the shelf, then volume needed.

**Numbers**
```calc
Landed cost: 9.50 + 0.80 + 1.10 = 11.40
After importer and wholesaler: 11.40 × 1.25 × 1.15 = 16.39
Shelf price including tax: 16.39 ÷ 70% × 1.1 = 25.76
Highest distillery price for a £32 shelf: 32 ÷ 1.1 × 70% ÷ 1.15 ÷ 1.25 − 1.90 = 12.27
Bottles at 1.5% share: 1.6M × 1.5% = 24,000
Profit at £9.50: 24,000 × (9.50 − 6.20) − 110,000 = −30,800
Profit at £12.27: 24,000 × (12.27 − 6.20) − 110,000 = 35,680
Break-even bottles at £12.27: 110,000 ÷ 6.07 ≈ 18,120
```

**Recommendation.** A small yes, and only at about £12.25 a bottle. Go through one importer focused on cocktail bars, with a two-year contract and shared promotion. Stop if sales are under 10,000 bottles in year 2.

**Coaching notes**
- Strong: works backwards from the shelf and finds £2.77 a bottle that would have been left for others.
- Weak: applies 30% as a mark-up on cost rather than a share of the retail price. That gives a £23 shelf price instead of £26.

---

## Case 12: Too many table legs

**Prompt.** A flat-pack furniture maker sells 1,900 products. The slowest 900 bring in 4% of its $300M sales. Should it drop them?

**Data for the 900**
- Gross margin 42%. Inventory $9M, costing 20% a year to hold.
- Each product costs $2,600 a year in production changeovers. Extra warehouse and picking cost $1.3M.
- 35% of their sales would move to other products. 70% of the inventory could be turned into cash.
- If asked what they are: about 150 are replacement parts for current ranges.

**Structure.** Margin lost, costs that truly disappear, sales that move elsewhere, one-off cash, and exceptions.

**Numbers**
```calc
Gross margin on the 900: 300M × 4% × 42% = 5.04M
Holding cost: 9M × 20% = 1.8M
Changeovers: 900 × 2,600 = 2.34M
Total cost that goes away: 1.8M + 2.34M + 1.3M = 5.44M
Margin kept through switching: 12M × 35% × 42% = 1.764M
Yearly gain: 5.44M − 5.04M + 1.764M = 2.164M
Cash released: 9M × 70% = 6.3M
Yearly gain from dropping 750: 2.164M × 750 ÷ 900 = 1.803M
Cash from dropping 750: 6.3M × 750 ÷ 900 = 5.25M
```

**Recommendation.** Drop about 750 over two seasons and keep the 150 replacement parts. Expect about $1.8M a year and about $5M in cash. Add a rule that a new product must replace an old one.

**Sensitivity.** The case depends on changeover time being used for something. If the freed hours stay idle, only wages saved count, and most of the $2.34M disappears.

**Coaching notes**
- Strong: asks which costs really go away.
- Weak: cuts by sales rank alone and removes the parts that keep customers loyal.
