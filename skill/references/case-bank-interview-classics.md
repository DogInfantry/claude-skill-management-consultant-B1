# Interview Case Set

Twelve complete cases for mock interviews. Each one separates what the candidate hears from what the interviewer holds back.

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

## How to run a case

1. Read the **Prompt** and stop. Do not mention the case type.
2. Give a line from **Interviewer data** only when the candidate asks for it or clearly needs it to move on.
3. Compare their structure with **Structure**. A different tree that covers the problem is fine.
4. Let them work the **Numbers** aloud. Correct a slip only if it would waste the rest of the case.
5. Ask for a 30-second recommendation, then compare with **Close**.
6. A case is used up once the answer has been shown. Re-test with a new one.

---

## 1. Night Ferry

**Prompt.** Our client runs one overnight ferry between two ports, 350 crossings a year. Yearly profit has dropped by about €1.8M in two years, although cabins are fuller than ever. The owner wants to know why and what to do.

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
```

**Insight.** The visible business improved while the invisible one left. Hauliers need to arrive before morning delivery slots, and the later sailing misses them.

**Close.** Move departure back to around 20:30. Even if cabins lose 3 points of occupancy, that costs about €1,000 a crossing against up to €4,284 of freight. Test with the five largest hauliers before changing the timetable.

**Trap.** Building a passenger marketing plan because the prompt talks about cabins. Fuel is a real cost but explains less than a third of the gross decline.

---

## 2. Full but Poorer

**Prompt.** A cold-storage operator has filled its warehouse to 88%, up from 80%. Revenue has fallen. The chief executive thinks the finance team has made a mistake. Have they?

**Interviewer data**
- 40,000 pallet positions.
- Storage fee $3.60 per pallet per week. Handling fee $9.50 per pallet, charged once and covering in and out.
- Average stay was 4 weeks. It is now 9.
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
Average fee that restores revenue: (191,200 − 37,156) ÷ 35,200 ≈ $4.38
Fee after week four that gives this average over nine weeks: 3.60 + (4.38 − 3.60) × 9 ÷ 5 ≈ $5.00
```

**Insight.** Finance is right. The building earns from movement as well as space. Occupancy went up because pallets stopped moving.

**Close.** Add a long-stay rate of about $5.00 a week after week four. Set a target for turns as well as occupancy. Put slow pallets on the high, hard-to-reach racks.

**Trap.** Celebrating occupancy. Another is proposing more sales effort for a site that is almost full.

---

## 3. One More Town

**Prompt.** A company rents and washes workwear for small businesses. Sales have grown 15% in two years, and its margin has almost vanished. What is happening?

**Interviewer data**
- Revenue per stop $38. Laundry and garment cost per stop $12.
- A van and driver cost $1,150 a day.
- Stops per van per day: 52 two years ago, 44 now.
- 60 vans, 250 days a year.
- If asked where growth came from: customers in new towns.

**Structure.** Margin per van-day = stops × (revenue − laundry cost) − van cost. Check price, laundry cost and stops in turn.

**Numbers**
```calc
Contribution per stop: $38 − $12 = $26
Van-day then: 52 × $26 − $1,150 = $202
Van-day now: 44 × $26 − $1,150 = −$6
Break-even stops: 1,150 ÷ 26 = 44.2
Yearly effect: 60 × 250 × (202 + 6) = 3,120,000
```

**Insight.** Each new customer looks profitable at $26. The van that visits them is not. The unit of profit is the route, not the customer.

**Close.** Set a minimum density before opening a town. Serve thin towns every second week with double the garments, which nearly halves the van-days. Sell or swap routes that cannot reach 48 stops.

**Trap.** Cutting laundry cost. Even a 10% saving gives $1.20 a stop, about $53 a van-day, a quarter of what density lost.

---

## 4. Quiet Walls

**Prompt.** A Portuguese maker of cork flooring wants to sell acoustic wall panels for offices. Should it, and how?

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

**Prompt.** A group of 30 veterinary clinics wants to launch vans that visit pets at home. Is it a good idea?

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

**Prompt.** A museum rents audio guides for $6. Few visitors take one. The director is choosing between a paid app and including the guide in the ticket. Which?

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

**Prompt.** A firm rents wooden pallets to manufacturers at $5.50 a trip. Trips are steady but profit is falling, and it keeps having to buy more pallets. How should it change its pricing?

**Interviewer data**
- A pallet used to return in 30 days. It now takes 48.
- Collection and handling cost $3.20 a trip. Owning a pallet costs $9 a year.
- The spread is wide: some customers return in 20 days, others in 75.

**Structure.** Profit per pallet per year = trips per year × (price − handling) − ownership cost. Then ask what drives trips per year, and who controls it.

**Numbers**
```calc
Trips per year then: 365 ÷ 30 = 12.2
Trips per year now: 365 ÷ 48 = 7.6
Profit per pallet then: 12.2 × ($5.50 − $3.20) − $9 = $19.06
Profit per pallet now: 7.6 × ($5.50 − $3.20) − $9 = $8.48
New price, 20-day customer: 3.90 + 20 × 0.045 = 4.80
New price, 48-day customer: 3.90 + 48 × 0.045 = 6.06
New price, 75-day customer: 3.90 + 75 × 0.045 = 7.275
Profit per pallet at 48 days: 7.6 × ($6.06 − $3.20) − $9 ≈ $12.74
```

**Insight.** The client sells time but charges for trips. Slow customers get weeks of free use, paid for by fast ones.

**Close.** Move to $3.90 a trip plus 4.5 cents a day. Fast customers pay 13% less and will welcome it. Slow ones pay more or speed up, and both outcomes help. Start with contract renewals and give every customer a report on their own return time.

**Trap.** A flat price rise. It drives away the fast, profitable customers and keeps the slow ones.

---

## 8. Two Bakeries

**Prompt.** An industrial bread maker can buy a smaller rival for €66M. The board likes the savings from closing one plant. Should it buy?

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

**Prompt.** A private equity fund can buy a company that sells booking software to marinas, for $60M. Revenue grows 22% a year. The fund needs a 25% yearly return over four years. Invest?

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

**Prompt.** A power-tool maker promises repairs in 5 days and takes 14. The service manager has asked for ten more technicians. Do you agree?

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

**Prompt.** A regional government can spend about $1.6M a year on protecting homes from floods. It is choosing between text-message warnings for everyone and flood doors for a few. Which is better value?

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

**Prompt.** An investor wants to put €3M into a 400-hectare kelp farm. Dried kelp sells to food and animal-feed makers. Would you invest?

**Interviewer data**
- Yield 15 tonnes of wet kelp per hectare. Drying leaves 12% of the weight.
- 30% meets food grade at €2,400 a tonne. The rest sells as feed at €900.
- Farming costs €1,900 a hectare. Drying costs €320 per dry tonne.
- If asked about food grade: faster drying after harvest could raise it to 55%.

**Structure.** Output, then price mix, then cost, then what has to improve, then the size of the first step.

**Numbers**
```calc
Dry output: 400 × 15 × 12% = 720
Average price: 30% × €2,400 + 70% × €900 = €1,350
Revenue: 720 × €1,350 = €972,000
Cost: 400 × €1,900 + 720 × €320 = €990,400
Profit today: 972,000 − 990,400 = −18,400
Average price at 55% food grade: 55% × €2,400 + 45% × €900 = €1,725
Profit at 55%: 720 × €1,725 − €990,400 = €251,600
Payback in years: 3,000,000 ÷ 251,600 = 11.9
```

**Insight.** This is a quality business, not a volume business. More hectares at 30% food grade only add losses.

**Close.** Do not fund 400 hectares. Offer about €0.4M for a 40-hectare pilot with on-site drying. Release more money only if two harvests reach 55% food grade and drying cost falls by a third, since quality alone still takes 12 years to pay back.

**Trap.** Sizing the global seaweed market. The unit economics settle the question before market size matters.
