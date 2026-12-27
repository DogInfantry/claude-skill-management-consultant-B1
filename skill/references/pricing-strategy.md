# Pricing Strategy: The Full Toolkit

Pricing is the highest-leverage lever in any P&L. A 1% improvement in price typically generates 3-5x more EBITDA impact than a 1% improvement in volume or a 1% reduction in variable costs. Yet it's systematically underinvested in most companies.

---

## Contents
- [The Three Pricing Approaches (and Their Limits)](#the-three-pricing-approaches-and-their-limits)
- [Understanding Willingness to Pay](#understanding-willingness-to-pay)
- [Economic Value to the Customer (EVC): A Worked Calculation](#economic-value-to-the-customer-evc-a-worked-calculation)
- [The Price Waterfall](#the-price-waterfall)
- [Price Architecture](#price-architecture)
- [Scarcity and Auction Pricing](#scarcity-and-auction-pricing)
- [Access and Tiered Pricing](#access-and-tiered-pricing)
- [Pricing Execution: Where Margin Leaks in Sales](#pricing-execution-where-margin-leaks-in-sales)
- [Pricing Diagnostics: Where to Start](#pricing-diagnostics-where-to-start)

## The Three Pricing Approaches (and Their Limits)

**Cost-plus pricing:** Price = Cost × (1 + target margin). Simple, predictable, defensible internally. The problem: it's entirely inward-looking. It ignores what customers are willing to pay and what competitors charge. In competitive markets, cost-plus either over-prices (losing volume) or under-prices (leaving money on the table).

**Competitor-based pricing:** Price to win relative to alternatives. Useful when you're entering a market or when there's a clear reference price. The problem: it anchors you to competitors' pricing mistakes. If the market is collectively under-pricing, you under-price with it.

**Value-based pricing:** Price = share of the economic value you create for the customer. The theoretically correct approach. The problem: it requires you to understand customer value creation deeply, which most companies don't. When done well, it's the highest-margin pricing approach.

In practice, sophisticated pricing uses all three as inputs — value-based sets the ceiling, competitor-based establishes the reference range, cost-plus establishes the floor.

---

## Understanding Willingness to Pay

Willingness to pay (WTP) is the maximum price a customer will pay before choosing the next-best alternative. WTP varies by:
- Customer segment (enterprise vs. SMB vs. consumer)
- Use case (the value created in one application vs. another)
- Context (urgency, switching costs, alternatives)
- Relationship maturity

**How to measure WTP:**

*Van Westendorp Price Sensitivity Meter (best for new products/services):*
Survey customers with four questions:
1. At what price would this product feel too cheap (raising quality concerns)?
2. At what price would this product feel like a bargain?
3. At what price would this product feel expensive but still worth it?
4. At what price would this product feel too expensive to consider?

Plot the cumulative % curves for each response. Four intersections emerge:
- **Point of Marginal Cheapness (PMC):** Too cheap × Expensive curves intersect — lower bound of acceptable pricing
- **Point of Marginal Expensiveness (PME):** Too expensive × Cheap curves intersect — upper bound
- **Indifference Price Point (IPP):** Where Cheap × Expensive curves intersect — neutral point
- **Optimal Price Point (OPP):** Where Too Cheap × Too Expensive intersect — highest acceptance

The PMC-to-PME range is your acceptable price range. OPP is your anchor for initial pricing decisions.

*Conjoint analysis (best for established products with multiple attributes):*
Present customers with sets of product configurations (varying price, features, terms) and ask them to choose. Statistical analysis reveals the implicit weight customers place on each attribute including price. More sophisticated than Van Westendorp but requires larger sample and more setup.

*Direct competitive benchmarking:*
Map your price vs. competitor prices vs. the value differential. If you deliver 20% more value than Competitor A but price 5% below them, you're leaving significant money on the table.

---

## Economic Value to the Customer (EVC): A Worked Calculation

Stated willingness to pay tells you what customers *say*. EVC tells you what the product is *worth* to them: the price at which a rational customer is indifferent between your product and the next-best alternative, once every cost difference over an equal horizon is counted.

**EVC = reference price (next-best alternative, adjusted to equal life/output) + positive differentiation value (costs avoided, revenue gained) − negative differentiation value (switching cost, perceived risk)**

**Worked example [ILLUSTRATIVE]: a longer-life industrial conveyor belt.** The incumbent belt costs $10,000 and lasts 12 months. The new belt lasts 18 months and runs with lower friction. Each changeover costs the customer $8,000 ($6,000 of lost production during downtime plus $2,000 of labour). The lower friction saves $1,500 of energy a year. Switching means a one-off $3,000 trial and requalification. Compare over 36 months, the first horizon on which both belts complete whole lives:

```
Incumbent: 3 belts × ($10,000 + $8,000 changeover)            = $54,000
New:       2 belts × P + 2 × $8,000 − $4,500 energy + $3,000 switching
Indifference: 2P + $14,500 = $54,000                    →  P = $19,750 (EVC)

Per new belt:
  Life-adjusted reference: 1.5 × $10,000                        $15,000
  + Changeover avoided: $8,000 ÷ 2                             + $4,000
  + Energy saved: $4,500 ÷ 2                                   + $2,250
  − Switching cost: $3,000 ÷ 2                                 − $1,500
  EVC                                                           $19,750
  Differentiation value vs the $10,000 reference                 $9,750
```

**Setting the price inside the range.** Cost floor (unit cost $7,000) < reference ($10,000) < price < EVC ($19,750). Pricing *at* EVC leaves the customer no reason to switch. A new entrant typically captures 30–60% of the differentiation value. At **$15,000**, the supplier takes ~51% ($5,000 of the $9,750) and the customer saves $4,750 a belt, which is $9,500 (≈18%) off the 36-month total cost of $54,000. That saving is the sales story.

**Common slip.** Pricing on life alone. A belt that lasts 50% longer is worth more than 50% extra once avoided changeovers and energy are counted.

**Aha.** EVC differs by segment because the differentiation drivers do. A site that runs 24/7 loses far more per changeover than a single-shift site, so one list price either under-prices the first or prices the second out. Use the EVC drivers to set segment prices or value-based tiers.

**Trap.** Building EVC from the supplier's view of product benefits instead of the customer's P&L, and forgetting negative differentiation (switching cost, new-supplier risk). Also check that the claimed benefit exists in use. A "longer life" is worth nothing if the customer replaces the product on a fixed schedule anyway.

For drill-length pricing cases, see Part C of `references/case-bank-worked.md`. For a B2B pricing-unit case, see case 7 in `references/case-bank-interview-classics.md`.

---

## The Price Waterfall

Most B2B companies don't know their real selling price. List price and pocket price are often 25-40% apart.

**Mapping the waterfall:**
Start with list price and identify every discount layer:
1. Contractual discounts (negotiated annually, by segment or account size)
2. Volume rebates (paid at end of period based on purchase volume)
3. Promotional discounts (time-limited promotions)
4. Payment term discounts (early payment incentives — 2/10 net 30 means 36% annualized)
5. Off-invoice allowances (marketing development funds, co-op advertising, training support)
6. Distributor/channel margins (if applicable)
7. Returns and credits

*Example for a B2B software company:*
- List price: $100k
- Contractual discount (-20%): -$20k
- Volume rebate (-5%): -$5k
- Early payment discount (-2%): -$1.6k
- Implementation absorbed (-8%): -$8k
- **Pocket price: $65.4k** (35% below list)

The analysis question: where is value leaking that could be recovered? Typical opportunities:
- **Discount rationalization:** Are discounts correlated with deal size, strategic value, or risk — or are they just salespeople negotiating? If there's no pattern, you're giving away margin arbitrarily.
- **Off-invoice allowances:** Often untracked and unrecovered. Map them and tie them to specific outcomes (co-op allowances paid against measurable marketing activity).
- **Payment term arbitrage:** 2% for early payment sounds small but at scale it adds up. Model the cost and see if it's worth paying.

---

## Price Architecture

Price architecture is the structure of your pricing — tiers, bundles, usage bases — distinct from price levels.

**Good/Better/Best (versioning):**
Three tiers (basic, standard, premium) anchored by the premium tier. Anchoring effect: most customers choose the middle tier, but the premium tier's existence makes the middle tier feel reasonable. The premium tier also captures high-willingness-to-pay customers who would have paid more for the standard.

Designing tiers: the Good tier should feel complete but limited. The Better tier should feel like the obvious default. The Best tier should feel aspirational but justified.

**Usage-based pricing:**
Price per transaction, per unit consumed, per API call, per active user. Aligns your revenue with the value customers receive — which means customers pay more when they get more value. Reduces adoption barrier (low commitment to start) but creates revenue variability.

Best fit: when customer value scales clearly with usage, and when there's a simple, auditable usage metric. SaaS companies increasingly move here from seat-based pricing.

**Outcome-based pricing:**
You charge based on results delivered, not inputs consumed. The highest form of value-based pricing. Also the hardest to implement — requires clear outcome measurement, attribution agreement, and risk tolerance on both sides.

Best fit: when outcomes are clearly measurable, attributable to your product/service, and significant enough to share economically.

**Bundle vs. unbundle:**
Bundling combines multiple offerings at a discount to list — increases perceived value, reduces price sensitivity, raises switching costs (they're using multiple products). Unbundling separates offerings so customers only buy what they need — lowers adoption barrier, can reveal willingness to pay by component, often used to match a lower-cost competitor.

---

## Scarcity and Auction Pricing

When supply is small and fixed, and buyers differ widely in what they would pay, a list price is a guess. Too low and resellers take the gain. Too high and the item sits unsold.

**Three checks first**
1. How many people could and would buy, compared with the number for sale?
2. What truly limits supply: cost, capacity or choice?
3. Do buyers want attention or privacy?

**Choosing the method**

| Situation | Use |
|---|---|
| Few items, buyers influenced by each other | Open auction |
| Buyers want privacy, or one buyer scares off others | Sealed bids |
| Several identical items | One clearing price for all winners |
| Many items, modest spread in value | List price with deposits and a waiting list |
| Few serious bidders | Any of these, with a reserve price |

**Worked example [ILLUSTRATIVE].** A distillery releases 40 casks a year. At £20,000 they sell out in an hour, and some are resold for twice that.

```calc
Interested buyers: 6,000 × 4% = 240
Buyers per cask: 240 ÷ 40 = 6
Income at the list price: 40 × 20,000 = 800,000
Ten casks at auction, thirty at a new list price: 10 × 38,000 + 30 × 24,000 = 1,100,000
```

Auction the ten most distinctive casks to learn what the best buyers will pay. Use that to set a higher list price for the rest, and keep a share for long-standing members. Set the reserve at the list price, not at cost.

**Insight.** Scarcity pricing starts with counting buyers, not costs.

**Trap.** Early-bird discounts on something that sells out anyway.

---

## Access and Tiered Pricing

Some products should reach people who cannot pay the main price: vaccines, essential medicines, seeds, learning software. Charge each group what fits its means, recover shared costs from those who can pay, and stop cheap supply leaking back.

**Design rules**
- Group by ability to pay, not only by country.
- The lowest price should cover the cost of making and delivering one more unit.
- Match the channel to the group: private sale, government tender, donor purchase or a licence to a local maker.
- Limit leakage with different packs, controlled distribution and confidential net prices.
- Remember that a government may respond to a high price by licensing a local producer or by quoting your low price elsewhere.

**Worked example [ILLUSTRATIVE].** A firm sells a poultry vaccine that costs $0.35 a dose. Large farms buy 4M doses at $1.80. A government would buy 10M doses for smallholders. A local maker could supply 12M more under licence at $0.45, paying 6%.

```calc
Large farms: 4M × (1.80 − 0.35) = 5.8M
Government at $0.60: 10M × (0.60 − 0.35) = 2.5M
Licence income: 12M × 0.45 × 6% = 324k
Government at $0.90 if it accepts: 10M × (0.90 − 0.35) = 5.5M
Expected at $0.90 with a 50% chance it backs a local rival: 50% × 5.5M − 50% × 20% × 5.8M = 2.17M
```

At $0.90 the firm might also lose a fifth of its large-farm sales to the new rival. The lower price earns more on average and protects the main market.

**Insight.** The limit is what the buyer's government will tolerate, not what the buyer would pay.

**Trap.** Setting one "emerging-market price" by dividing development cost by doses. That cost is recovered across all groups, mainly the richest.

---

## Pricing Execution: Where Margin Leaks in Sales

The best pricing strategy fails if sales doesn't execute it. The most common execution failures:

**Undisciplined discounting.** Sales reps offer discounts reactively (when the customer asks) rather than strategically (when it's necessary to close a deal that wouldn't otherwise close). Fix: implement a discount approval matrix — small discounts pre-approved, larger discounts require management sign-off. Track discount rate by rep and make it visible.

**No price discipline on renewals.** Acquiring new customers at better pricing than renewing existing ones. Fix: price increases on renewals should be planned and systematic — not a surprise to the customer, not an afterthought to the sales team.

**No value anchoring before price.** Salespeople discussing price before establishing value context. Fix: train sales to quantify economic value created before introducing price. "You'll save X hours per week across your 50 analysts at $Y per hour loaded cost — that's $Z per year. Our pricing is..." frames the conversation very differently.

**Ignoring competitive price response.** When a competitor drops price, the reflexive response is to match. Often this is wrong — price wars destroy value for everyone. Before matching, ask: Is this competitor move rational? Can they sustain it? What's our value differential that justifies our premium?

---

## Pricing Diagnostics: Where to Start

When diagnosing a pricing problem, run these analyses in sequence:

1. **Build the price waterfall** — understand realized vs. list price by segment and channel
2. **Analyze discount patterns** — correlation of discount depth with deal size, rep, segment, sales cycle length
3. **Compare realized price vs. value delivered** — are you capturing an appropriate share of value?
4. **Benchmark vs. competitors** — are you priced appropriately for your value positioning?
5. **Analyze price elasticity** — what happened to volume when you raised/lowered prices historically?
6. **Assess architecture fit** — is your pricing structure aligned with how customers derive value?

Most companies find their biggest opportunity in steps 2 and 3: margin leaking through undisciplined discounting, and systematic under-pricing relative to value delivered.
