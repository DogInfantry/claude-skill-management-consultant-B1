# Semiconductors and Hardware

Use this for chip designers, chip factories, equipment and packaging firms, makers of electronic devices, and any company deciding whether to design its own chip. It covers who earns what, how a factory makes money, why the industry swings, where the risk sits on the map, and what governments pay for or forbid.

Worked examples are `[ILLUSTRATIVE]`. Real figures carry a date and a link, and were checked in late December 2026. **This sector moves faster than any other in this library.** Trade rules can change in a week and prices in a month, so look up anything you plan to quote. For India, use the semiconductor section of `india-sector-primers.md`.

## Contents
- [The short version](#the-short-version)
- [Figures that are often quoted wrongly](#figures-that-are-often-quoted-wrongly)
- [The chain from design to device](#the-chain-from-design-to-device)
- [Size and cycle](#size-and-cycle)
- [Business models and margins](#business-models-and-margins)
- [Inside a chip factory](#inside-a-chip-factory)
- [What better yield is worth](#what-better-yield-is-worth)
- [New chips and old chips](#new-chips-and-old-chips)
- [Where chips are made](#where-chips-are-made)
- [What a factory at home costs](#what-a-factory-at-home-costs)
- [Subsidies and trade rules, December 2026](#subsidies-and-trade-rules-december-2026)
- [Stock, shortages and the bullwhip](#stock-shortages-and-the-bullwhip)
- [Design your own chip or buy one](#design-your-own-chip-or-buy-one)
- [Devices and other hardware](#devices-and-other-hardware)
- [Mergers](#mergers)
- [Typical projects](#typical-projects)
- [Case interview angles](#case-interview-angles)
- [Traps](#traps)
- [Terms](#terms)

## The short version

1. Three businesses share one name: designing chips, making chips, and making the machines that make chips. Their economics have little in common.
2. A chip factory is almost all fixed cost. How full it is decides whether it earns money.
3. Memory is a commodity with violent prices. Do not judge a memory company, or the whole market, on one year.
4. The newest chips are made in very few places. That is a strength for the makers and a risk for everyone else.
5. Government is now a customer, a shareholder and a gatekeeper. Put policy in the base case, not in the appendix.

## Figures that are often quoted wrongly

| Often said | What the record shows |
|---|---|
| "Chip sales fell 20 to 30% in 2023" | The market [fell 8.2%, from $574.1B to $526.8B](https://www.semiconductors.org/global-semiconductor-sales-decrease-8-2-in-2023-market-rebounds-late-in-year/). Memory fell far more, and other parts grew |
| "Foundries earn 40 to 50% gross margin" | One does better and others do worse. In 2025: TSMC 60%, UMC 29%, GlobalFoundries 25% |
| "Makers that design their own chips earn 45 to 55%" | In 2025, Texas Instruments earned 57% and Intel 35% |
| "90% of advanced chips come from Taiwan" | It depends on the line drawn. For logic below 10 nanometres, Taiwan had [69% of world capacity in 2022](https://www.semiconductors.org/wp-content/uploads/2024/05/Report_Emerging-Resilience-in-the-Semiconductor-Supply-Chain.pdf) and South Korea 31%. The share is higher for the very newest chips |
| "The CHIPS Act is $52B of factory subsidy" | [$39B was for factories](https://www.semiconductors.org/wp-content/uploads/2024/05/Report_Emerging-Resilience-in-the-Semiconductor-Supply-Chain.pdf) and [about $11B for research](https://www.gao.gov/products/gao-26-109121). The tax credit is separate and may be worth more |

## The chain from design to device

| Step | Who | What they sell | What protects them |
|---|---|---|---|
| **Design tools and building blocks** | A few software and licensing firms | Tools, ready-made circuit designs | Decades of code, and the cost of switching |
| **Design only (fabless)** | Nvidia, AMD, Qualcomm | Chips made by others | Design, software and developer habits |
| **Making for others (foundry)** | TSMC, Samsung, SMIC, UMC, GlobalFoundries | Finished wafers | Process skill, trust, scale |
| **Design and make (IDM)** | Intel, Texas Instruments, Micron, SK Hynix, Infineon | Their own chips | Factories, product range, long customer ties |
| **Machines and materials** | ASML, Applied Materials, Tokyo Electron | Equipment, chemicals, wafers | Science, service, near-monopolies in single steps |
| **Packaging and testing** | ASE, Amkor, and foundries themselves | Assembled, tested chips | Cost, and now skill in joining several chips together |
| **Devices** | Phone, car, server and industrial makers | The product | Brand, software, distribution |

**Ask where the scarce step is.** Profit sits there, and it moves. In recent years it has sat with AI chip design, the newest factories, fast memory and advanced packaging at different times.

## Size and cycle

| Year | World chip sales | Change on the year before |
|---|---|---|
| 2022 | $574.1B | |
| 2023 | $526.8B | −8.2% |
| 2025 | [$795.6B](https://www.semiconductors.org/?p=31318) | +26% |
| 2026 forecast | $1,803B | +127% |
| 2027 forecast | $2,599B | +44% |

Forecasts: [World Semiconductor Trade Statistics, 1 December 2026](https://www.wsts.org/esraCMS/extension/media/f/WST/7884/WSTS-Autumn-FC-Release-2026-12-01-draft.pdf). Sales in the single month of October 2026 were [$182.7B, up 150% on a year before](https://www.semiconductors.org/global-semiconductor-sales-increase-5-9-month-to-month-in-october/).

**These numbers are extraordinary. Read them with care.** Memory is forecast to rise about 345% in 2026 and pass $1 trillion. The forecasters name large price rises as a main cause, along with demand for AI. Leave memory out, and growth is strong but far lower: logic 55%, analog 20%, sensors about 1%.

**One company shows the swing.** Micron makes memory:

| Financial year | Sales | Gross margin |
|---|---|---|
| 2022 | $30.8B | 45% |
| 2023 | $15.5B | −9% |
| 2026 | $133.2B | 81% |

```calc
Micron sales change, 2022 to 2023: 15.540 ÷ 30.758 − 1 = −49.5%
Micron gross margin 2023: −1.416 ÷ 15.540 = −9.1%
Micron gross margin 2026: 107.504 ÷ 133.188 = 80.7%
```

Source: [Micron annual report, October 2026](https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm) and earlier reports.

**Why it swings.** A factory takes years to build, so capacity arrives after the shortage that caused it. Once built, it is worth running at almost any price above the cost of materials. Every maker thinks the same way, so prices fall together.

**What to do with this in a case:**
- Value a company on profit across a full cycle, never on the peak or the trough.
- Split growth into volume, price and mix. Price is what goes away.
- Ask whether customers are using the chips or storing them.
- Watch spending plans. When every maker is adding capacity at once, the next fall is being built.

## Business models and margins

| Company | Model | Year | Sales | Gross margin | Research, share of sales | Factories and equipment, share of sales |
|---|---|---|---|---|---|---|
| **Nvidia** | Design only | to Jan 2026 | $215.9B | 71% | 9% | 3% |
| **AMD** | Design only | 2025 | $34.6B | 50% | 23% | 3% |
| **TSMC** | Foundry, newest chips | 2025 | NT$3,809B | 60% | 6% | 33% |
| **UMC** | Foundry, older chips | 2025 | NT$238B | 29% | 7% | 20% |
| **GlobalFoundries** | Foundry, older and special chips | 2025 | $6.8B | 25% | 8% | 11% |
| **Texas Instruments** | Designs and makes, analog | 2025 | $17.7B | 57% | 12% | 26% |
| **Intel** | Designs and makes, processors | 2025 | $52.9B | 35% | 26% | 28% |
| **Micron** | Designs and makes, memory | to Sept 2026 | $133.2B | 81% | 4% | 23% |

Sources: company annual reports for [Nvidia](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm), [AMD](https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/amd-20251227.htm), [TSMC](https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm), [UMC](https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm), [GlobalFoundries](https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm), [Texas Instruments](https://www.sec.gov/Archives/edgar/data/97476/000009747626000059/txn-20251231.htm), [Intel](https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm) and [Micron](https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm). The spending column uses cash paid for property and equipment.

```calc
Nvidia gross margin: 153.463 ÷ 215.938 = 71.1%
AMD gross margin: 17.152 ÷ 34.639 = 49.5%
TSMC gross margin: 2,281.3 ÷ 3,809.1 = 59.9%
UMC gross margin: 68.906 ÷ 237.553 = 29.0%
GlobalFoundries gross margin: 1.690 ÷ 6.791 = 24.9%
Texas Instruments gross margin: 10.083 ÷ 17.682 = 57.0%
Intel gross margin: 18.375 ÷ 52.853 = 34.8%
```

**What the table says:**
- **The model does not set the margin. Position does.** Three foundries earn 60%, 29% and 25%.
- **Fabless is not free of risk.** It swaps factory cost for dependence on a supplier, and for research that must succeed every two years.
- **Analog is the quiet good business.** Products sell for ten years or more, each customer is small, and old equipment works. Texas Instruments still chose heavy spending on factories, which holds down cash today.
- **Share of sales can mislead at a peak.** Micron's research looks like 4% only because prices jumped. In 2023 it was 20%.

**The best single test** is return on all the money invested, through a full cycle. Gross margin ignores the factory. Profit before depreciation ignores it completely, and should never be used to compare a foundry with a design firm.

## Inside a chip factory

A new factory costs billions. Most of the money goes on machines that are written off over about five years, whether or not they run. `[ILLUSTRATIVE]` factory with room for 50,000 wafers a month and $3B a year of fixed cost:

```calc
Wafers a year when full: 50,000 × 12 = 600,000
Fixed cost for each wafer when full: 3B ÷ 600,000 = 5,000
Gross profit at 90% full, price $12,000 and materials $3,000: 600,000 × 90% × (12,000 − 3,000) − 3B = 1.86B
Gross margin at 90% full: 1.86B ÷ (600,000 × 90% × 12,000) = 28.7%
Gross profit at 70% full: 600,000 × 70% × (12,000 − 3,000) − 3B = 0.78B
Gross margin at 70% full: 0.78B ÷ (600,000 × 70% × 12,000) = 15.5%
Break-even: 3B ÷ (600,000 × 9,000) = 55.6%
```

Falling from 90% to 70% full cuts volume by 22% and gross profit by 58%.

**Three things follow:**
- In a weak market, a factory will accept low prices to stay full. Expect it from rivals, and plan for it.
- Old factories become very profitable after the machines are written off. Compare cash cost as well as book cost.
- Long contracts, with money paid in advance, are how factories share this risk with customers. Read who pays if volumes fall short.

## What better yield is worth

Yield is the share of chips on a wafer that work. This is a favourite case question, and most answers stop too early.

A 300 mm wafer costs $10,000 to make. Each chip is 100 square millimetres and sells for $40. Yield rises from 70% to 85%. `[ILLUSTRATIVE]`

```calc
Chips that fit on a wafer: 3.1416 × 150^2 ÷ 100 − 3.1416 × 300 ÷ (2 × 100)^0.5 = 640
Good chips before: 640 × 70% = 448
Good chips after: 640 × 85% = 544
Cost per good chip before: 10,000 ÷ 448 = 22.32
Cost per good chip after: 10,000 ÷ 544 = 18.38
Cost saving per chip: 1 − 70 ÷ 85 = 17.6%
Extra chips per wafer: 85 ÷ 70 − 1 = 21.4%
```

**Now ask the question that decides the value: is the factory sold out?**

```calc
Sold out, 20,000 wafers a month, extra yearly sales: 96 × 40 × 20,000 × 12 = 921.6M
Not sold out, wafers no longer needed: 20,000 × 12 × 17.6% = 42,240
Not sold out, yearly saving at $3,000 of materials each: 42,240 × 3,000 = 126.72M
```

The same engineering result is worth seven times more when demand exceeds supply. If the factory is not full, the machines and most staff are already paid for, so only materials are saved.

**Size of chip matters too.** Faults land at random, so a large chip is more likely to catch one. With 0.2 faults per square centimetre:

```calc
Yield of a chip of 1 square cm: 2.718^(−(1 × 0.2)) = 81.9%
Yield of a chip of 6 square cm: 2.718^(−(6 × 0.2)) = 30.1%
```

That is why firms now build large products from several small chips joined in one package. It also moves cost and difficulty from the wafer to the packaging.

**Improve in this order:** find the few faults that cause most of the loss, compare the best machine with the worst, shorten the time from fault to discovery, and only then buy new equipment. New processes improve quickly at first, so ask where on the learning curve the factory is.

## New chips and old chips

| | Newest generations | Older generations |
|---|---|---|
| **Used in** | Phones, data centres, AI | Cars, factories, power, home goods |
| **Makers** | Three or so | Many, with fast growth in China |
| **Cost to design one** | Very high, so only large volumes pay | Low, so small volumes work |
| **Competition on** | Performance and access to capacity | Price, reliability, long supply |
| **Main risk** | Losing the lead, or one customer | Too much capacity |

**"Old" does not mean unimportant.** A missing part that costs a dollar can stop a car worth $40,000. In a shortage, the newest chips get the headlines and the oldest ones stop the production line.

**Before moving a product to a newer generation,** compare saving per chip with the cost of design and testing, and with years of remaining sales. For a part sold for ten years in small numbers, staying put is often right.

## Where chips are made

Share of world capacity for logic chips below 10 nanometres:

| | 2022 | 2032 forecast |
|---|---|---|
| **Taiwan** | 69% | 47% |
| **South Korea** | 31% | 9% |
| **United States** | 0% | 28% |
| **Europe** | 0% | 6% |
| **Japan** | 0% | 5% |

Source: [industry study, May 2024](https://www.semiconductors.org/wp-content/uploads/2024/05/Report_Emerging-Resilience-in-the-Semiconductor-Supply-Chain.pdf), made before several later delays and announcements. Treat 2032 as a direction, not a fact.

**One company dominates contract manufacturing.** In the third quarter of 2026, [TSMC had 74% of foundry sales](https://www.trendforce.com/presscenter/news/20261210-13349.html). SMIC had 5.1%, just behind Samsung.

**Concentration is a chain, not a point.** Certain machines, chemicals and packaging steps also depend on one or two suppliers. A new factory in Arizona or Dresden still needs them, and its chips may still travel to Asia for packaging. Map every step before calling a supply chain "safe".

**A useful risk table for a client:**

| Question | Why |
|---|---|
| Which of our products need a chip with one source? | This is the exposure |
| How long would a second source take to approve? | Often one to two years, longer for cars and medical products |
| How many weeks could we run on stock? | This is the time available to react |
| What does a stopped week cost? | This is what protection is worth |

## What a factory at home costs

A [2020 industry study](https://www.semiconductors.org/wp-content/uploads/2020/09/Government-Incentives-and-US-Competitiveness-in-Semiconductor-Manufacturing-Sep-2020.pdf) found that owning a new US factory for ten years cost about 30% more than in Taiwan, South Korea or Singapore, and 37 to 50% more than in China. It put 40 to 70% of the gap down to government support, not wages. The study came from the industry's own association while it was asking for support, so look for a second source.

A more recent signal comes from the market leader. TSMC [expects overseas factories to cut its gross margin](https://investor.tsmc.com/english/quarterly-results/2026/q2) by 2 to 3 points in early years and 3 to 4 points later (results call, July 2026).

**Do subsidies close the gap?** `[ILLUSTRATIVE]` $30B of ten-year cost in Asia, 30% more in the US, and $18B of spending that earns a 35% credit:

```calc
Extra cost in the US: 30B × 30% = 9B
Tax credit: 18B × 35% = 6.3B
Gap left after a $1.5B grant: 9B − 6.3B − 1.5B = 1.2B
Gap per wafer over ten years at 40,000 a month: 1.2B ÷ (40,000 × 12 × 10) = 250
```

Support covers most of the gap here. The rest must come from customers who will pay for safety. **That is the real question in most of these cases:** many customers praise local supply, and few sign a contract at a higher price. Ask for signatures, not opinions.

**Also count:** slower building, too few trained staff, suppliers who are not nearby, and lower yield at the start.

## Subsidies and trade rules, December 2026

A guide to the questions, not legal advice. Check each line on the day you use it.

| Rule | Position when checked |
|---|---|
| **US grants (CHIPS Act)** | By July 2026, [$31.7B had been awarded to 24 companies for 49 projects](https://www.gao.gov/products/gao-26-109121). About $13.1B had been paid by April 2026, as projects met agreed steps |
| **Government as shareholder** | In August 2025 the US turned unpaid grants to Intel into an [$8.9B purchase of shares](https://www.intc.com/news-events/press-releases/detail/1748/intel-and-trump-administration-reach-historic-agreement-to). Support can now come with ownership |
| **US tax credit** | [35% of qualifying investment](https://www.law.cornell.edu/uscode/text/26/48D), up from 25%. **Construction must begin by 31 December 2026.** A bill to extend it had been introduced. No extension was found |
| **US tariffs** | [25% on certain advanced computing chips](https://www.whitehouse.gov/presidential-actions/2026/01/adjusting-imports-of-semiconductors-semiconductor-manufacturing-equipment-and-their-derivative-products-into-the-united-states/) since January 2026, with exceptions, including chips for US data centres. A wider second stage was recommended. None was found in force |
| **US export controls on China** | In place since October 2022 and changed many times. In January 2026, licences for some earlier AI chips moved to [case-by-case review](https://www.everycrsreport.com/files/2026-12-02_R48642_4669e0b3dfc3d3e41628409ea90b59e7fd8138e3.html). A rule that also covers firms at least 50% owned by listed companies is suspended until 10 January 2027 |
| **New US export law** | [Congress passed a package](https://www.insideglobaltech.com/2026/12/23/congress-passes-tighter-chip-export-controls-in-final-hours-of-119th-congress/) on 20 and 21 December 2026. It presumes refusal for the most advanced AI chips to China. Check whether it has been signed |
| **European Union** | The [goal of 20% of world output by 2030](https://www.eca.europa.eu/ECAHTMLNews/NEWS-SR-2025-12/en/body.html) is very unlikely to be met, by the EU auditors' own judgement. The Commission [proposed a second Chips Act in June 2026](https://digital-strategy.ec.europa.eu/en/policies/european-chips-act) |

**How to use policy in a business case:**
- Show the result with support, without it, and with support two years late.
- Read the conditions: limits on expansion in China, profit sharing, building deadlines, staff commitments.
- Grants arrive as milestones are met. The company still finances the building.
- For exports, ask four questions: what is it, where is it going, who will use it, and what for? Include owners behind the buyer.

**Selling to China is a scenario, not a number.** Model full access, limited access and none. Then add a second effect: controls push Chinese buyers to local suppliers, who may later compete elsewhere.

## Stock, shortages and the bullwhip

Making a chip takes months, and approving a new one takes longer. So customers order early, order extra when worried, and stop suddenly when calm. Small changes in real demand become large changes in orders.

End demand falls 10%. A customer who used 100 chips a week held 16 weeks of stock and now wants 10. `[ILLUSTRATIVE]`

```calc
Chips used in the next 26 weeks: 26 × 90 = 2,340
Stock no longer wanted: 16 × 100 − 10 × 90 = 700
Orders placed in 26 weeks: 2,340 − 700 = 1,640
Change from normal orders: 1,640 ÷ 2,600 − 1 = −36.9%
```

A 10% fall in use became a 37% fall in orders. The same thing runs in reverse in a recovery, and looks like a boom.

**Signs that orders are not demand:** customers will not say how many products they will build, stock at distributors is rising, the same project appears from several buyers, and orders can be cancelled free of charge.

**What helps a chip maker:** track sales out of distributors, not into them. Ask for deposits. Share supply by proven use, not by who shouts. Keep half-finished stock that can become several products.

**What helps a chip buyer:** sort parts by how hard they are to replace, not by price. Hold more of cheap, single-source parts, where a year of cover may cost less than one lost day. Sign long contracts for the few that matter. Design products to accept two alternatives.

```calc
Cost of holding a year of a $0.50 part for 200,000 units, at 15% a year: 200,000 × 0.5 × 15% = 15,000
```

Fifteen thousand dollars a year against a stopped line is not a hard choice. Few companies make it, because purchasing is judged on stock.

## Design your own chip or buy one

Large technology, car and phone companies ask this every year. `[ILLUSTRATIVE]` A cloud company buys chips at $4,000 each. Its own would cost $2,500 to make, after $400M of design, software and first production.

```calc
Units to break even: 400M ÷ (4,000 − 2,500) = 266,667
Gain over three years at 150,000 a year: 3 × 150,000 × 1,500 − 400M = 275M
Gain if a design fault costs a year: 2 × 150,000 × 1,500 − 400M = 50M
```

One year of delay takes away most of the gain. Delay is common.

| Choose | When |
|---|---|
| **Buy** | Volume is modest, needs change quickly, or software tied to the supplier matters most |
| **Adapt with a partner** | Large volume, but no full design team. A specialist designs to your needs |
| **Design your own** | Very large and steady volume, a workload unlike other people's, and money for the **next two** generations as well |

**Questions that change the answer:**
1. Is the saving measured against today's price, or the price the supplier would offer once threatened? The threat alone may be worth more than the chip.
2. Who writes and maintains the software? It is often the larger half of the cost.
3. Can we get factory and packaging capacity? A design without capacity is a drawing.
4. What happens if the workload changes in the two to three years before it arrives?

## Devices and other hardware

For phones, sensors, appliances, robots and industrial machines the questions differ.

**Price and cost.** `[ILLUSTRATIVE]` connected device sold at $200 in shops:

```calc
Company receives after a 30% shop margin: 200 × (1 − 30%) = 140
Cost of parts, assembly, freight and duty: 62 + 9 + 7 + 6 = 84
Cost of returns and repairs at 4% of units: 4% × 140 = 5.6
Margin per unit: 140 − 84 − 5.6 = 50.4
Units to recover $3M of design and tooling: 3M ÷ 50.4 = 59,524
```

Teams often compare parts cost with shop price, and see 69% margin where there is 36%.

```calc
Margin on what the company receives: 50.4 ÷ 140 = 36.0%
```

**What decides success:**
- **Cash.** Parts are paid for months before customers pay. Growth can empty the bank account. Work out the days between the two.
- **Forecast error.** Too many means discounts. Too few means lost season. Commit in stages and keep options on parts.
- **Yield and returns in the first months.** Do not go to full volume until returns from early units are understood.
- **What follows the sale.** Supplies, service and subscriptions can earn more than the device. Count only the share of owners who really pay.
- **One supplier for one part.** See the risk table above.

**Common slip:** promising a cost reduction from volume without asking the supplier. Parts get cheaper with volume. Design changes usually save more.

## Mergers

**Why companies merge:** a wider product range for the same customers, shared research, access to scarce skills, or scale in a mature product. Cost savings come mostly from research and overheads, and rarely from factories. Products cannot be moved between factories quickly.

**What makes these deals different:**
- **Approval is a main risk.** Regulators in several countries, China included, may each delay or stop a deal. Allow 12 to 24 months, and agree who bears the cost of failure. See `case-studies/ma-broadcom-qualcomm-national-security-block.md`.
- **Engineers are the asset.** If the best designers leave in the first year, the price was wrong. Settle product plans early, because unclear plans make people leave.
- **Customers think in years.** They need a promise that parts will stay available.
- **Timing in the cycle.** Prices for companies follow profits. Buying at the peak is the classic mistake.

**Should a design firm buy a foundry?** Usually not. `[ILLUSTRATIVE]`

```calc
Design firm gross profit: 10B × 55% = 5.5B
Foundry gross profit: 4B × 25% = 1B
Combined gross margin: (5.5B + 1B) ÷ 14B = 46.4%
Foundry gross profit if rivals of the new owner leave, taking 25% of sales at a 65% margin before fixed cost: 1B − 4B × 25% × 65% = 0.35B
```

Other customers compete with the new owner and fear for their designs. When they go, the factory empties. The deal can make sense for special processes, guaranteed supply, or a government that shares the cost. A long contract with a deposit usually buys the same safety for less.

## Typical projects

| Project | Question answered | Output |
|---|---|---|
| **Supply risk** | Where could we be stopped, and what is protection worth? | Parts map, second sources, stock rules, cost |
| **Factory improvement** | How do we raise output without new machines? | Loss tree, yield and uptime plan |
| **Site choice** | Where should the next factory go? | Ten-year cost, support, staff, risk |
| **Public support** | What can we claim and what must we promise? | Case for support, conditions, cash plan |
| **Own chip or bought chip** | Is our volume enough? | Break-even, partner options, team plan |
| **Portfolio** | Which products deserve the engineers? | Return on research by product, projects to stop |
| **Pricing** | Are we paid for scarcity and for value? | Price by customer and use, contract terms |
| **Demand planning** | What do customers really use? | Forecast from end markets, allocation rules |
| **Integration** | How do we keep people and products? | Product plan, retention, customer promises |

**Working with engineers.** Ask to walk through the factory or the design review in the first week. Say what you do not know. Bring data they do not have, such as customer use, prices and rivals' plans. Never present their own yield data back to them as a discovery.

## Case interview angles

**1. "Yield goes from 70% to 85%. What is it worth?"** Cost per good chip falls 17.6%, not 15%. Output rises 21.4%. Then ask if the factory is sold out, because that changes the value several times over.

**2. "Should a car maker design its own chip?"** Start with volume and how different its needs are. Then the full cost over two generations, access to capacity, and the price a supplier would offer to keep the business. Many should define what they need and share the design with a partner.

**3. "A chip maker's sales fell 30% while its customers' sales fell 8%. Why?"** Customers are using up stock. Estimate how many weeks remain and when orders return to the level of use. Do not cut the product or the engineers for a stock correction.

**4. "Should a government pay for a chip factory?"** Set out the goal first: jobs, security or an industry. Each leads to a different design. Compare cost for each job with cost for each week of protected supply. Older chips may protect more of the economy than the newest ones.

**5. "Estimate yearly demand for chips in cars."** Cars built a year × chips per car, split into ordinary and electric cars. Then value by type, because a few expensive parts are most of the money. State which one the interviewer wants: units or value.

**6. "A foundry for older chips is 65% full. What should it do?"** Work out the break-even level. Then compare lower prices, special products with fewer rivals, closing the oldest line, and long contracts. The trap is cutting prices in a market where rivals will follow.

## Traps

- **Reading a boom in price as growth in use.**
- **Applying one gross margin to an entire business model.**
- **Using profit before depreciation** for a company that lives on machines.
- **Saying "move production" as if it took a quarter.** It takes years, and each customer must approve the new source.
- **Calling a supply chain safe** because the last step is at home.
- **Counting announced investment as built.** Ask what is running, how full, and at what yield.
- **Quoting a trade rule from memory.**
- **Forgetting packaging and memory** when sizing the capacity for an AI chip.
- **Assuming the newest chip is the best business.** Many old ones earn more on the money invested.

## Terms

| Term | Meaning |
|---|---|
| **Wafer** | The round slice of silicon on which many chips are made |
| **Die** | One chip, before packaging |
| **Node** | A generation of manufacturing, named in nanometres. Now a label more than a measurement |
| **Fabless, foundry, IDM** | Designs only, makes only, does both |
| **Yield** | Share of dies that work |
| **Utilisation** | How full the factory is |
| **Tape-out** | The moment a design is sent to be made |
| **HBM** | Fast stacked memory placed beside AI chips |
| **ASIC** | A chip designed for one use |
| **OSAT** | A company that packages and tests chips for others |
| **NRE** | One-off cost of design and tooling |
| **Wafer starts per month** | The usual measure of factory size |
