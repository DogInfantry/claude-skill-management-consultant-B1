# Interview Case Set

Fifteen complete cases for mock interviews. Each one separates what the candidate hears from what the interviewer holds back.

All figures are `[ILLUSTRATIVE]`. Score with `case-facilitation-and-scoring.md`. Shorter drills: `case-bank-worked.md`. Longer cases: `practice-cases-quantified.md`.

## Contents
| # | Case | Type | Sector | Level |
|---|---|---|---|---|
| 1 | [Night Ferry](#1-night-ferry) | Profitability | Transport | Core |
| 2 | [Full but Poorer](#2-full-but-poorer) | Profitability | Logistics | Advanced |
| 3 | [One More Town](#3-one-more-town) | Profitability | Business services | Core |
| 4 | [Quiet Walls](#4-quiet-walls) | Market entry | Building materials | Core |
| 5 | [Vet on Wheels](#5-vet-on-wheels) | New service | Animal health | Advanced |
| 6 | [Gallery in Your Ear](#6-gallery-in-your-ear) | Pricing | Culture | Core |
| 7 | [Pallets That Linger](#7-pallets-that-linger) | Pricing | Logistics | Advanced |
| 8 | [Two Bakeries](#8-two-bakeries) | Acquisition | Food | Advanced |
| 9 | [Harbour Software](#9-harbour-software) | Investment | Software | Advanced |
| 10 | [Fourteen Days](#10-fourteen-days) | Operations | Consumer durables | Core |
| 11 | [High Water](#11-high-water) | Public sector | Government | Core |
| 12 | [Kelp](#12-kelp) | Sizing and investment | Agriculture | Core |
| 13 | [Clear Water](#13-clear-water) | Growth | Home services | Core |
| 14 | [Tents and Cabins](#14-tents-and-cabins) | Growth | Hospitality | Core |
| 15 | [Going Up](#15-going-up) | Growth | Building services | Advanced |

## How to run a case

1. Read the **Prompt** and stop. Do not mention the case type. It already gives the client's size, goal and deadline.
2. Give a line from **Interviewer data** only when the candidate asks for it or clearly needs it to move on.
3. Compare their structure with **Structure**. A different tree that covers the problem is fine.
4. Let them work the **Numbers** aloud. Correct a slip only if it would waste the rest of the case.
5. Ask for a 30-second recommendation, then compare with **Close**.
6. A case is used up once the answer has been shown. Re-test with a new one.

---

## 1. Night Ferry

**Prompt.** Our client owns one overnight ferry between two ports. It makes 350 crossings a year and has sales of about €15M. Yearly profit has dropped by about €1.8M in two years, although the passenger cabins are fuller than ever. The family that owns it wants that money back within a year and will not buy a second ship. What has gone wrong, and what should they do?

**Interviewer data**
- Cabins: 200. Occupancy 82% then, 84% now. Revenue per cabin €165 then, €168 now.
- Freight deck: 1,800 lane metres. Fill 78% then, 61% now. Price €14 per lane metre, unchanged.
- Fuel per crossing: €21,000 then, €23,000 now. Other costs flat.
- If asked what changed: departure moved from 20:00 to 22:30 last year, because passengers preferred it.

**Structure.** Profit per crossing = cabins + freight + onboard spend − fuel − fixed. Compare each line before and after, then explain the one that moved.

**Numbers**
```calc
Cabin revenue then: 200 × 82% × €165 = €27,060
Cabin revenue now: 200 × 84% × €168 = €28,224
Freight then: 1,800 × 78% × €14 = €19,656
Freight now: 1,800 × 61% × €14 = €15,372
Freight change: €15,372 − €19,656 = −€4,284
Net change per crossing: 1,164 − 4,284 − 2,000 = −5,120
Per year: −5,120 × 350 = −1,792,000
Sales now: (28,224 + 15,372) × 350 ≈ 15.3M
Won back by the earlier sailing: (4,284 − 1,000) × 350 = 1,149,400
```

**Insight.** The visible business improved while the invisible one left. Hauliers need to arrive before morning delivery slots, and the later sailing misses them.

**Close.** Move departure back to around 20:30. Even if cabins lose 3 points of occupancy, that costs about €1,000 a crossing against up to €4,284 of freight. That wins back about €1.1M of the €1.8M. Most of the rest is fuel, so tell the family early. Test with the five largest hauliers before changing the timetable.

**Trap.** Building a passenger marketing plan because the prompt talks about cabins. Fuel is a real cost but explains less than a third of the gross decline.

---

## 2. Full but Poorer

**Prompt.** Our client runs one large cold-storage warehouse for food companies, with sales of about $8.5M a year. Yearly profit has fallen from about $1.7M to $0.3M in twelve months. Over the same period the building has gone from 80% to 88% full. The chief executive suspects a mistake in the accounts and wants profit back above $1.5M within a year. What is going on, and what should they do?

**Interviewer data**
- 40,000 pallet positions.
- Storage fee $3.60 per pallet per week. Handling fee $9.50 per pallet, charged once and covering in and out.
- Average stay was 4 weeks. It is now 9.
- Running costs are $8.2M a year, the same as before. Fees have not changed.
- If asked who the new customers are: importers holding safety stock.

**Structure.** Revenue = storage (pallets in house × weekly fee) + handling (pallets passing through × fee). Pallets passing through = pallets in house ÷ weeks of stay.

**Numbers**
```calc
Storage then: 40,000 × 80% × $3.60 = $115,200
Handling then: 32,000 ÷ 4 × $9.50 = $76,000
Weekly total then: 115,200 + 76,000 = 191,200
Storage now: 40,000 × 88% × $3.60 = $126,720
Handling now: 35,200 ÷ 9 × $9.50 ≈ $37,156
Weekly total now: 126,720 + 37,156 = 163,876
Yearly change: (163,876 − 191,200) × 52 ≈ −1.42M
Profit then: 191,200 × 52 − 8.2M = 1,742,400
Profit now: 163,876 × 52 − 8.2M = 321,552
Average fee that restores revenue: (191,200 − 37,156) ÷ 35,200 ≈ $4.38
Fee after week four that gives this average over nine weeks: 3.60 + (4.38 − 3.60) × 9 ÷ 5 ≈ $5.00
```

**Insight.** The accounts are right. The building earns from movement as well as space. Occupancy went up because pallets stopped moving.

**Close.** Add a long-stay rate of about $5.00 a week after week four. Set a target for turns as well as occupancy. Put slow pallets on the high, hard-to-reach racks.

**Trap.** Hunting for higher costs. Costs have not moved and sales have. Another is proposing more sales effort for a site that is almost full.

---

## 3. One More Town

**Prompt.** Our client rents and washes workwear for small businesses such as garages and restaurants. Sales have grown 15% in two years, to about $25M. Two years ago it kept about ten cents of every dollar of sales as profit. Now it only breaks even. The founder wants the old margin back within 18 months. What has happened, and what should they do?

**Interviewer data**
- Revenue per stop $38. Laundry and garment cost per stop $12.
- A van and driver cost $1,150 a day.
- Stops per van per day: 52 two years ago, 44 now.
- 44 vans two years ago, 60 now. 250 days a year.
- If asked where growth came from: customers in new towns.

**Structure.** Margin per van-day = stops × (revenue − laundry cost) − van cost. Check price, laundry cost and stops in turn.

**Numbers**
```calc
Contribution per stop: $38 − $12 = $26
Van-day then: 52 × $26 − $1,150 = $202
Van-day now: 44 × $26 − $1,150 = −$6
Break-even stops: 1,150 ÷ 26 = 44.2
Yearly effect: 60 × 250 × (202 + 6) = 3,120,000
Sales then: 44 × 250 × 52 × $38 = $21,736,000
Sales now: 60 × 250 × 44 × $38 = $25,080,000
Margin then: 202 ÷ (52 × 38) = 10.2%
```

**Insight.** Each new customer looks profitable at $26. The van that visits them is not. The unit of profit is the route, not the customer.

**Close.** Set a minimum density before opening a town. Serve thin towns every second week with double the garments, which nearly halves the van-days. Sell or swap routes that cannot reach 48 stops.

**Trap.** Cutting laundry cost. Even a 10% saving gives $1.20 a stop, about $53 a van-day, a quarter of what density lost.

---

## 4. Quiet Walls

**Prompt.** Our client makes cork flooring in Portugal. Sales are about €60M a year and have been flat for three years. Its engineers have found a way to make acoustic wall panels for offices from the same cork. The board has set aside up to €5M and wants at least €2M of extra yearly profit by the third year. Should the company enter this market, and if so, how?

**Interviewer data**
- Office acoustic panels in its target countries: €420M a year, growing 8%.
- 35% of purchases are specified by architects, who already know the brand. The rest goes through contractors on price.
- Expected share of the architect segment by year 3: 6%. Contribution margin 38%.
- New line €3.5M. Added fixed cost €2.1M a year.
- If asked about rules: panels need fire certification, nine months and €0.3M.

**Structure.** Is the reachable segment big enough? Can cork win there? Do the economics clear the hurdle? What must be true first?

**Numbers**
```calc
Market in year 3: 420 × 1.08^3 ≈ 529
Architect segment: 529 × 35% = 185.15
Revenue at 6%: 185.15 × 6% ≈ 11.1
Contribution: 11.1 × 38% ≈ 4.2
Year-3 profit before tax, €M: 4.2 − 2.1 = 2.1
Break-even share of the segment: 2.1 ÷ (185.15 × 38%) ≈ 3%
```

**Insight.** The headline market is €420M, but the winnable part is a third of it. Within that part the client needs only half its expected share to break even.

**Close.** Go, in two steps. Spend €0.3M on certification and a small outsourced batch. Commit the €3.5M line once ten architect practices have specified the product.

**Trap.** Applying the 6% to the full market, which triples the prize. Another is leaving fire certification to a "risks" list when it decides the timing.

---

## 5. Vet on Wheels

**Prompt.** Our client owns 30 veterinary clinics in one region, with sales of about $45M. Pet owners keep asking for home visits. The operations director proposes ten vans, each with a vet and a nurse, starting next spring. The owners will agree only if the service earns money within two years. Should they go ahead, and on what terms?

**Interviewer data**
- A van costs $140,000 and lasts 5 years. A vet and nurse cost $165,000 a year. Running costs are $30,000.
- 7 visits a day, 240 days. A clinic vet sees 14.
- Revenue per visit $145 plus a $35 travel fee. Variable cost is 30% of the $145.
- 40% of van visits would come from existing clinic customers.

**Structure.** Van economics on their own, then the effect on the clinics, then what would make it work.

**Numbers**
```calc
Visits per year: 7 × 240 = 1,680
Contribution per visit: 145 × 70% + 35 = 136.5
Yearly contribution: 1,680 × 136.5 = 229,320
Van profit: 229,320 − 165,000 − 30,000 − 140,000 ÷ 5 = 6,320
Clinic contribution lost: 1,680 × 40% × 145 × 70% = 68,208
Net effect: 6,320 − 68,208 = −61,888
At 9 visits and 20% from clinics: 9 × 240 × 136.5 − 223,000 − 9 × 240 × 20% × 101.5 = 27,992
```

**Insight.** The van breaks even alone and loses money for the group. Two things fix it: denser routes and customers the clinics do not reach.

**Close.** Pilot two vans, limited to areas without a clinic and to visits that suit the home, such as elderly pets and end-of-life care. Book by postcode and day to reach nine visits. Stop if fewer than 80% of customers are new after six months.

**Trap.** Approving on the van's own profit. If clinics are full with a waiting list, though, the lost visits get refilled and the answer changes. Good candidates ask.

---

## 6. Gallery in Your Ear

**Prompt.** Our client is a museum with 900,000 visitors a year and a $16 ticket. It rents audio guides at the desk for $6, and fewer than one visitor in ten takes one. The devices are wearing out and must be replaced before next summer. The director can offer a paid phone app, or put the guide into every ticket. The new service must earn more than today's. Which should they choose?

**Interviewer data**
- 900,000 visitors a year. Ticket $16.
- Devices: 8% take-up, $1 handling per use, $150,000 fixed.
- App: $3, expected take-up 18%, 15% store commission, $90,000 a year to run.
- Included: ticket rises $0.75. Research suggests 1.5% fewer visitors. Same $90,000 to run.

**Structure.** Compare yearly contribution of three options, then test the assumption each depends on, then consider the museum's mission.

**Numbers**
```calc
Devices today: 900,000 × 8% × ($6 − $1) − 150,000 = 210,000
App: 900,000 × 18% × $3 × 85% − 90,000 = 323,100
Included, extra ticket income: 900,000 × 98.5% × $0.75 = 664,875
Included, lost tickets: 900,000 × 1.5% × $16 = 216,000
Included, total: 664,875 − 216,000 − 90,000 = 358,875
Visitor loss at which both tie: (675,000 − 90,000 − 323,100) ÷ (675,000 + 14,400,000) ≈ 1.74%
```

**Insight.** Including the guide wins by a little and rests on one fragile number. If visitors fall by more than about 1.7%, the app is better.

**Close.** Include it, because every visitor gets a better experience and the money is at least as good. Run a six-week price test first, and keep the app as the fallback.

**Trap.** Reporting a $36,000 difference as a clear win when the visitor-loss estimate could easily be off by half a point.

---

## 7. Pallets That Linger

**Prompt.** Our client rents wooden pallets to manufacturers, who ship goods on them to shops. It charges $5.50 a trip and handles about 7.6 million trips a year, so sales are about $42M. Trips and price have been steady for three years. Yearly profit has still slipped from about $12M to $8.5M, and the company keeps having to buy more pallets. The chief executive wants to be back at $12M within two years. How should it change its pricing?

**Interviewer data**
- A pallet used to return in 30 days. It now takes 48.
- Collection and handling cost $3.20 a trip. Owning a pallet costs $9 a year.
- The spread is wide: some customers return in 20 days, others in 75.
- It owns 1 million pallets. It needed about 620,000 when they came back in 30 days.

**Structure.** Profit per pallet per year = trips per year × (price − handling) − ownership cost. Then ask what drives trips per year, and who controls it.

**Numbers**
```calc
Trips per year then: 365 ÷ 30 = 12.2
Trips per year now: 365 ÷ 48 = 7.6
Profit per pallet then: 12.2 × ($5.50 − $3.20) − $9 = $19.06
Profit per pallet now: 7.6 × ($5.50 − $3.20) − $9 = $8.48
Pallets needed then: 7,600,000 ÷ 12.2 ≈ 623,000
Yearly profit then: 623,000 × 19.06 ≈ 11.9M
Yearly profit now: 1,000,000 × 8.48 ≈ 8.5M
New price, 20-day customer: 3.90 + 20 × 0.045 = 4.80
New price, 48-day customer: 3.90 + 48 × 0.045 = 6.06
New price, 75-day customer: 3.90 + 75 × 0.045 = 7.275
Profit per pallet at 48 days: 7.6 × ($6.06 − $3.20) − $9 ≈ $12.74
Yearly profit at the new price: 1,000,000 × 12.74 ≈ 12.7M
```

**Insight.** The client sells time but charges for trips. Slow customers get weeks of free use, paid for by fast ones.

**Close.** Move to $3.90 a trip plus 4.5 cents a day. Fast customers pay 13% less and will welcome it. Slow ones pay more or speed up, and both outcomes help. Start with contract renewals and give every customer a report on their own return time.

**Trap.** A flat price rise. It drives away the fast, profitable customers and keeps the slow ones.

---

## 8. Two Bakeries

**Prompt.** Our client bakes bread for supermarkets, with sales of about €140M. A smaller rival with two plants and sales of €80M is for sale at €66M. The board likes the savings from closing one of the rival's plants. It wants a yearly cash return of 11% before tax, and the seller wants an answer in six weeks. Should our client buy, and at what price?

**Interviewer data**
- Target: revenue €80M, EBITDA €6M, maintenance capex €2M across both plants after closure.
- Closing the target's smaller plant saves €3.4M a year.
- Joint flour buying: 2% off €50M.
- Expect to lose 5% of the target's revenue, at a 30% contribution margin.
- One-off costs €7M. The board wants an 11% pre-tax cash return.
- If asked about capacity: the client can make 120,000 tonnes and makes 85,000. The plant to be closed makes 28,000.

**Structure.** What is the target worth alone? What are the net savings? Can they be delivered? What is the highest price that meets the hurdle?

**Numbers**
```calc
Lost customers: 80 × 5% × 30% = 1.2
Net yearly savings, €M: 3.4 + 50 × 2% − 1.2 = 3.2
EBITDA after savings: 6 + 3.2 = 9.2
Cash return: (9.2 − 2) ÷ (66 + 7) = 9.9%
Highest price at 11%: (9.2 − 2) ÷ 11% − 7 = 58.5
Client plant use after closure: (85 + 28) ÷ 120 = 94%
```

**Insight.** At €66M the seller is paid for savings the buyer has to earn. The same plan also runs the remaining plant at 94%, with no room for holiday peaks.

**Close.** Bid up to €58M. Keep one line from the closed plant for peak weeks, or show that peak demand can be met at 94%. Walk away above that price.

**Trap.** Leaving out lost customers and one-off costs. Together they move the return by about three points.

---

## 9. Harbour Software

**Prompt.** Our client is a private equity fund. It can buy a company that sells booking software to marinas, with $12M of yearly recurring revenue. Revenue grows 22% a year, and the managers expect that to continue for the next four years. The seller wants $60M and expects bids by the end of the month. The fund needs a 25% yearly return and would sell after four years. Should it invest, and at what price?

**Interviewer data**
- Recurring revenue $12M from 1,900 marinas. There are about 9,000 marinas large enough to buy.
- Revenue per marina rises about 4% a year, and few leave.
- Management plans 22% growth for four years. Similar companies sell for 4.5 times revenue.
- No debt in the base case.

**Structure.** What does the plan need to be true? What is it worth at exit? What price gives the required return?

**Numbers**
```calc
Revenue in year 4: 12 × 1.22^4 ≈ 26.6
Revenue per marina now: 12,000,000 ÷ 1,900 ≈ 6,316
Revenue per marina in year 4: 6,316 × 1.04^4 ≈ 7,389
Marinas needed: 26,600,000 ÷ 7,389 ≈ 3,600
Share of all marinas: 3,600 ÷ 9,000 = 40%
Exit value: 26.6 × 4.5 = 119.7
Yearly return at $60M: (119.7 ÷ 60)^(1 ÷ 4) − 1 ≈ 18.9%
Price for a 25% return: 119.7 ÷ 1.25^4 ≈ 49
```

**Insight.** The return misses the hurdle even if everything goes to plan, and the plan needs the company to nearly double its share of a small market.

**Close.** Decline at $60M. Offer about $49M, or come back if the company can show a second product, such as payments, that raises revenue per marina.

**Trap.** Accepting 22% growth without asking how many customers are left to win.

---

## 10. Fourteen Days

**Prompt.** Our client makes power tools and repairs about 210 a day in one central workshop. It promises customers five days. Repairs now take 14, and complaints have doubled in a year. The service manager has asked for ten more technicians on top of today's 30. The chief executive wants to keep the five-day promise within six months. Should they approve the hires, or do something else?

**Interviewer data**
- 210 tools arrive a day. 30 technicians each repair 8 a day.
- 38% of repairs wait for a part, 12 days on average.
- 25% need the customer to approve a quote, which takes 6 days.
- If asked how work is released: each model is worked one day a week, and every tool queues twice, for diagnosis and for repair.
- If asked about parts: stocking the 40 most-used ones would cut the 38% to 10%.

**Structure.** Compare capacity with arrivals. Then follow one tool through every wait. Work in progress = arrivals × days in the system.

**Numbers**
```calc
Technician capacity: 30 × 8 = 240
Load on technicians: 210 ÷ 240 = 87.5%
Tools in the building: 210 × 14 = 2,940
Waiting for parts: 210 × 38% × 12 = 957.6
Waiting for approval: 210 × 25% × 6 = 315
Everything else, mainly batching: 2,940 − 957.6 − 315 = 1,667.4
Parts wait falling from 38% to 10%: 210 × 28% × 12 = 705.6
Batching wait cut by 5 days: 210 × 5 = 1,050
Left in the building: 2,940 − 705.6 − 315 − 1,050 = 869.4
Days per repair: 869.4 ÷ 210 = 4.14
```

**Insight.** Technicians have spare time. Tools spend almost all of the 14 days waiting, not being repaired. More people would shorten none of the three waits.

**Close.** Decline the hires. Stock the 40 most-used parts, let customers pre-approve repairs up to a set price, and work every model daily. That reaches about four days.

**Trap.** Treating a long queue as proof of too little capacity.

---

## 11. High Water

**Prompt.** Our client is a regional government. About 120,000 homes in its area are at risk of flooding. It can spend about $1.6M a year on protecting them, and the minister must announce a plan within three months. One option is text-message warnings for every home at risk. The other is flood doors for about 5,000 homes. The minister wants the plan that prevents the most damage for the money. Which should it be?

**Interviewer data**
- 120,000 homes at risk. A 2% chance of flooding a year on average. Average damage $24,000.
- Warnings: reach 70% of homes, 40% of those act, and acting cuts damage by 18%. $1.6M a year.
- Doors: 5,000 homes with an 8% yearly chance. $3,500 each, 15-year life, 60% less damage. The cost can be financed over the 15 years.

**Structure.** Damage avoided per dollar for each option. Then who benefits, and what could raise each result.

**Numbers**
```calc
Expected damage a year: 120,000 × 2% × $24,000 = $57,600,000
Avoided by warnings: 57,600,000 × 70% × 40% × 18% ≈ 2,903,000
Value per dollar, warnings: 2,903,000 ÷ 1,600,000 = 1.8
Avoided by doors: 5,000 × 8% × $24,000 × 60% = $5,760,000
Yearly cost of doors: 5,000 × $3,500 ÷ 15 ≈ $1,167,000
Value per dollar, doors: 5,760,000 ÷ 1,167,000 = 4.9
Extra from raising action to 55%: 57,600,000 × 70% × 15% × 18% ≈ 1,089,000
```

**Insight.** Risk is concentrated. The 5,000 most exposed homes carry four times the average risk, so protecting them is worth more per dollar than reaching everyone.

**Close.** Fund the doors first. Use what remains for a smaller warning service focused on getting people to act, because action is the weak link, not reach. Publish the selection rule so it is seen as fair.

**Trap.** Choosing on homes reached. Warnings reach 17 times more homes and avoid half the damage.

---

## 12. Kelp

**Prompt.** Our client is a private investor. A group of fishermen asks for €3M to start a 400-hectare kelp farm. They expect to sell about 720 tonnes of dried kelp a year to makers of food and animal feed. The investor wants the money back within eight years and must answer within two months. Should they invest, and on what terms?

**Interviewer data**
- Yield 15 tonnes of wet kelp per hectare. Drying leaves 12% of the weight.
- 30% meets food grade at €2,400 a tonne. The rest sells as feed at €900.
- Farming costs €1,900 a hectare. Drying costs €320 per dry tonne.
- If asked about food grade: faster drying after harvest could raise it to 48%.

**Structure.** Output, then price mix, then cost, then what has to improve, then the size of the first step.

**Numbers**
```calc
Dry output: 400 × 15 × 12% = 720
Average price: 30% × €2,400 + 70% × €900 = €1,350
Revenue: 720 × €1,350 = €972,000
Cost: 400 × €1,900 + 720 × €320 = €990,400
Profit today: 972,000 − 990,400 = −18,400
Average price at 48% food grade: 48% × €2,400 + 52% × €900 = €1,620
Profit at 48%: 720 × €1,620 − €990,400 = €176,000
Payback in years: 3,000,000 ÷ 176,000 = 17.0
```

**Insight.** This is a quality business, not a volume business. More hectares at 30% food grade only add losses.

**Close.** Do not fund 400 hectares. Offer about €0.4M for a 40-hectare pilot with on-site drying. Release more money only if two harvests reach 48% food grade and drying cost falls by a third, since quality alone still takes 17 years to pay back.

**Trap.** Sizing the global seaweed market. The unit economics settle the question before market size matters.

---

## 13. Clear Water

**Prompt.** Our client cleans and looks after private swimming pools. It visits 12,000 homes a week in one warm region and had sales of $21.6M last year. Growth was 15% a year and has slowed to 3%. The owner wants $30M within three years, without buying a competitor. How should the company get there?

**Interviewer data**
- Each home pays $150 a month. About 90,000 homes in the region have a pool, and 36,000 of them pay someone to look after it.
- 18% of customers leave each year. 2,520 new ones sign up.
- If asked why they leave: 60% have sold the house. Nobody contacts the buyer.
- Homes spend about $700 a year on pumps, heaters and resurfacing. The client does none of this and passes the calls to others.
- Advertising brings in a customer for about $450.

**Structure.** Sales in three years if nothing changes, then the gap, then customers kept, sold more, and won. Ask what stops each one today.

**Numbers**
```calc
Homes after year 1, nothing changed: 12,000 × 82% + 2,520 = 12,360
Year 2: 12,360 × 82% + 2,520 = 12,655
Year 3: 12,655 × 82% + 2,520 = 12,897
Sales with nothing changed: 12,897 × 1,800 ≈ 23.2M
Gap: 30 − 23.2 = 6.8
Yearly losses if half the buyers of sold homes sign up: 18% − 18% × 60% × 50% = 12.6%
Year 1: 12,000 × 87.4% + 2,520 = 13,008
Year 2: 13,008 × 87.4% + 2,520 = 13,889
Year 3: 13,889 × 87.4% + 2,520 = 14,659
Cleaning sales: 14,659 × 1,800 ≈ 26.4M
Repairs, if 35% buy from the client: 14,659 × 700 × 35% ≈ 3.6M
Total: 26.4 + 3.6 = 30.0
```

**Insight.** People move house and pools do not. The company loses most of its leavers at a front door it already visits every week.

**Close.** $30M is reachable with nothing to spare, so commit to $28M and aim for $30M. Start with an offer to every buyer of a serviced home. Test repairs with two technicians in one district before hiring more. Stop if fewer than a third of buyers have signed after six months.

**Trap.** Spending on advertising because 54,000 homes clean their own pool, while one customer in six leaves every year.

---

## 14. Tents and Cabins

**Prompt.** Our client runs 14 campsites on one coast, open 150 nights a year. Sales have been flat at about €13M for three years. Planners will not allow new sites. The family that owns it wants €17M within three years. Where should the extra €4M come from?

**Interviewer data**
- 2,380 tent pitches at €38 a night and 420 cabins at €110 a night.
- Cabins are 80% full. Tent pitches are 55% full: 95% on the 45 weekend nights and about 38% on the rest.
- Sites turn tents away at weekends. A test that raised weekend prices by 15% lost almost nobody.
- A 20% midweek discount raised midweek tents from 38% to 42% full.
- Cabins could open for 60 more nights in spring and autumn, about half full at €80.
- A pitch can be turned into a cabin for €32,000. The limit is 560 pitches. Extra cleaning costs €25 a night let.

**Structure.** Sales = places × nights open × share filled × price, for tents and cabins separately. Take the moves that need no building first, then work out how many cabins are still needed.

**Numbers**
```calc
Tent sales: 2,380 × 150 × 55% × 38 ≈ 7.5M
Cabin sales: 420 × 150 × 80% × 110 ≈ 5.5M
Weekend tent price up 15%: 2,380 × 45 × 95% × 38 × 15% ≈ 0.58M
Longer season for today's cabins: 420 × 60 × 50% × 80 ≈ 1.01M
Still to find: 4 − 0.58 − 1.01 = 2.41
Extra sales from one conversion: 150 × 80% × 110 + 60 × 50% × 80 − 150 × 55% × 38 = 12,465
Conversions needed: 2,410,000 ÷ 12,465 ≈ 193
Building cost: 193 × 32,000 ≈ 6.2M
Conversions if cabins were the only move, same season: 4,000,000 ÷ (150 × 80% × 110 − 150 × 55% × 38) ≈ 397
Extra cleaning per new cabin: (150 × 80% + 60 × 50%) × 25 = 3,750
Payback in years: 32,000 ÷ (12,465 − 3,750) = 3.7
Midweek tent income per pitch, full price then discounted: 38% × 38 − 42% × 38 × 80% = 1.67
```

**Insight.** The sites are full and empty at the same time. Pricing the full nights and opening for longer bring in 40% of the target and halve the building bill.

**Close.** Raise weekend prices this season, open today's cabins in spring and autumn, then convert about 200 pitches in two stages. Build the second stage only if the longer season reaches half full.

**Trap.** Filling midweek tents with discounts. The test shows it loses money: each pitch earns €1.67 less a night.

---

## 15. Going Up

**Prompt.** Our client maintains lifts in flats and offices in one large city. It looks after 6,000 lifts, has sales of £18M and grows 5% a year. The new chief executive has promised the board £27M in four years and plans to open in two more cities. Is that the right way to grow?

**Interviewer data**
- Each lift pays £3,000 a year and needs six visits. Parts cost £900.
- The city has 20,000 lifts. Contracts last three years.
- 60 engineers cost £75,000 each. Each has 1,200 hours a year on the road and on site.
- A visit takes 2 hours here, including travel. In a new city, with customers far apart, it would take 3.
- A new city also needs an office at £600,000 a year.
- If asked about hiring: training takes 18 months, and the company can add about 8 engineers a year after leavers.

**Structure.** What £27M means in lifts, what limits growth (customers, engineers or cash), then the same growth at home and in new cities compared on engineers and profit.

**Numbers**
```calc
Sales in four years at today's pace: 18 × 1.05^4 = 21.9
Lifts needed: 27,000,000 ÷ 3,000 = 9,000
Lifts per engineer here: 1,200 ÷ (6 × 2) = 100
Lifts per engineer in a new city: 1,200 ÷ (6 × 3) = 66.7
Engineers for 3,000 more lifts here: 3,000 ÷ 100 = 30
Engineers in new cities: 3,000 ÷ 66.7 ≈ 45
Engineers it can add in four years: 4 × 8 = 32
Contribution per lift here: 3,000 − 75,000 ÷ 100 − 900 = 1,350
Contribution per lift in a new city: 3,000 − 75,000 ÷ 66.7 − 900 ≈ 975
Yearly profit added here: 3,000 × 1,350 = 4,050,000
Yearly profit added in two new cities: 3,000 × 975 − 2 × 600,000 = 1,725,000
Rival contracts ending each year here: 14,000 ÷ 3 = 4,667
Share of them it must win: 750 ÷ 4,667 = 16%
```

**Insight.** Engineers are the limit, not customers. Every lift close to another lift makes the next one cheaper to serve, so distance costs more than competition.

**Close.** Grow at home first, street by street, and tell the board that £27M needs one in six of the rival contracts that end each year. Start hiring now, because training takes 18 months. Consider a second city only by buying a local firm that brings its own engineers.

**Trap.** Comparing the size of the new cities with the home market. Demand is large everywhere and settles nothing.
