# Cybersecurity

Use this when a client asks how much to spend on security, who should run it, how to recover from an attack, what the law requires, or what a target's security means for a deal. It is written for the business side of the table, not for engineers.

Worked examples are `[ILLUSTRATIVE]`. Real figures carry a date and a link. Facts were checked in December 2026. Laws and threat data move quickly, so look them up again before using them with a client.

## Contents
- [The short version](#the-short-version)
- [The market](#the-market)
- [What attacks look like now](#what-attacks-look-like-now)
- [What a breach costs](#what-a-breach-costs)
- [Is the spending worth it](#is-the-spending-worth-it)
- [Frameworks and when to use each](#frameworks-and-when-to-use-each)
- [Measures that help and measures that mislead](#measures-that-help-and-measures-that-mislead)
- [Run it yourself, buy it, or share it](#run-it-yourself-buy-it-or-share-it)
- [How a managed security provider makes money](#how-a-managed-security-provider-makes-money)
- [Zero trust without the slogan](#zero-trust-without-the-slogan)
- [Factories, utilities and hospitals](#factories-utilities-and-hospitals)
- [When an attack happens](#when-an-attack-happens)
- [Cyber insurance](#cyber-insurance)
- [The law, December 2026](#the-law-december-2026)
- [The board and the security chief](#the-board-and-the-security-chief)
- [Security in a deal](#security-in-a-deal)
- [Typical projects](#typical-projects)
- [Case interview angles](#case-interview-angles)
- [Traps](#traps)

## The short version

1. Security spending buys a lower chance of a bad day and a shorter bad day. The second is easier to prove.
2. Start from what stops the business: orders, payments, production, patient care. Then ask which systems those depend on.
3. Passing an audit shows that controls existed on the day of the audit. It does not show that they work.
4. Few companies are large enough to watch their own systems all night. Most should buy monitoring and keep the decisions.
5. The first hours of an incident are decided by what was prepared months earlier.

## The market

Three parts, bought in different ways:

| Part | 2025 | 2026 forecast | How it is bought |
|---|---|---|---|
| **Software** | $106B | $121B | Yearly subscriptions, often per user or device |
| **Services**, including consulting and managed security | $84B | $93B | Projects and multi-year contracts |
| **Network equipment** | $23B | $26B | Refresh cycles, now moving to subscriptions |
| **Total** | **$213B** | **$240B** | |

Basis: worldwide end-user spending, [Gartner, July 2025](https://www.gartner.com/en/newsroom/press-releases/2025-07-29-gartner-forecasts-worldwide-end-user-spending-on-information-security-to-total-213-billion-us-dollars-in-2025). A [February 2026 update](https://www.gartner.com/en/documents/7408930) raised 2026 to $244B, up 11.6% in constant currency.

```calc
Growth 2025 to 2026: 240 ÷ 213 − 1 = 12.7%
Services share of 2026 spending: 93 ÷ 240 ≈ 39%
```

**Use the definition, not the headline.** Other research houses count more hardware and services and publish totals tens of billions higher. Never mix two sources in one growth rate.

**What drives demand:** new rules, attacks on similar companies, insurance conditions, large customers who demand proof, and moves to cloud. Fear opens budgets. Rules keep them open.

**What limits it:** too few skilled people, too many overlapping tools, and buyers who cannot tell a good product from a poor one. This is a market where quality is hard to see, so reputation and references decide a great deal.

## What attacks look like now

| Finding | Figure | So what |
|---|---|---|
| Breaches involving a third party | 48% of breaches, up 60% in a year | Your suppliers are part of your risk |
| Breaches involving ransomware | 48%, up from 44% | Plan for lost operations, not only lost data |
| Break-ins through unpatched weaknesses | 31%, now the most common way in. Stolen passwords: 13% | Speed of repair matters more than it did |
| Time to fully fix a known, exploited weakness | Median 43 days, up from 32 | Attackers need far less |
| Ransomware victims who did not pay | 69%. Median payment among the rest: $139,875 | The ransom is usually the smallest part of the bill |

Source: [Verizon 2026 data breach report](https://www.verizon.com/business/resources/Te3/reports/2026-dbir-data-breach-investigations-report.pdf).

**Fraud is the quiet loss.** The FBI's complaint centre recorded [$20.9B of losses in 2025](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf). Business email fraud, where someone is tricked into paying the wrong account, was $3.0B of it. Ransomware was only $32M, but the FBI says that figure normally leaves out lost business, time and repair. The lesson is to ask what a number leaves out before comparing it.

A second check on a payment by phone, using a number already on file, costs almost nothing. It often returns more than the next security product.

## What a breach costs

[IBM's 2026 study](https://newsroom.ibm.com/2026-07-29-ibm-study-one-in-four-malicious-breaches-are-ai-enabled,-costing-companies-6-million-on-average) puts the global average at **$4.99M**, up 12% from $4.44M in 2025. The US average is $11.5M. Healthcare is the most expensive sector at $6.64M. The [full report](https://assets.ibm.com/adobe/assets/urn:aaid:aem:21111142-1251-4369-86fb-57b82f5bb108/original/as/Cost%20of%20a%20Data%20Breach%20Report%202026.pdf) covers 602 organisations breached between March 2025 and February 2026.

**How to use it well:**
- It is the cost **given** a breach. It says nothing about how likely one is.
- It is an average across very different companies. Build the client's own figure from its own operations.
- Companies using security automation widely paid less. They are also better run in other ways, so do not claim the whole gap as a benefit.

**Build the client's figure in five lines:** contribution lost while systems are down, extra cost of working by hand, response and rebuilding, legal cost and fines, and customers who leave.

A real example shows the shape. Marks & Spencer was attacked in April 2025. In November it put the direct cost at about [£136M, with £100M covered by insurance](https://www.theregister.com/2025/11/05/ms_pegs_cyberattack_cleanup_costs/). Earlier it had warned of about £300M of lost profit for the year. Lost trade was larger than the technical bill.

## Is the spending worth it

**Expected yearly loss = chance of the event × cost of the event.** A programme can cut either.

A manufacturer sells $400M a year over 250 working days. Today a serious attack is thought to be 8% likely each year and would stop it for 12 days. Better backups, stronger log-ins and monitoring cost $300,000 a year. They would halve the chance and cut the stoppage to 5 days. All figures `[ILLUSTRATIVE]`.

```calc
Sales a day: 400M ÷ 250 = 1.6M
Contribution lost today, at 35% margin and 40% of sales recovered later: 12 × 1.6M × 35% × (1 − 40%) = 4.032M
Cost of an event today, with $2.5M of response and rebuilding: 4.032M + 2.5M = 6.532M
Expected yearly loss today: 6.532M × 8% = 522,560
Cost of an event after, with $2M of response: 5 × 1.6M × 35% × (1 − 40%) + 2M = 3.68M
Expected yearly loss after: 3.68M × 4% = 147,200
Net yearly benefit: 522,560 − 147,200 − 300,000 = 75,360
```

The case is thin, and it rests on an 8% nobody can prove. So turn the question round. How likely must an attack be for this to pay?

```calc
Saving for each point of today's chance: 6.532M − 3.68M ÷ 2 = 4.692M
Break-even chance: 300,000 ÷ 4.692M = 6.4%
```

**What to tell the client:** "This pays if you believe a serious attack comes more often than about once in 16 years." A board can argue about that sentence. It cannot argue about a heat map.

**Then ask the survival question.** Expected value is the wrong test for a loss that could end the company. If 12 days of stoppage would break a loan covenant, buy the protection even when the average says no.

**Spend in this order.** The cheap basics remove most of the risk:

1. Strong log-ins for everyone, starting with administrators and remote access.
2. Backups that an attacker cannot reach, with a restore that has been **tested**.
3. Fast repair of weaknesses on anything facing the internet.
4. Monitoring of laptops and servers, day and night.
5. A practised response plan.
6. Only then the more specialised tools.

## Frameworks and when to use each

| Framework | What it is | Use it to | Not for |
|---|---|---|---|
| **[NIST CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)** (2024) | Six functions: govern, identify, protect, detect, respond, recover | Structure an assessment and talk to a board | Proving compliance. It has no certificate |
| **ISO/IEC 27001:2022** | A standard for managing security, with an outside audit | Satisfy customers and tenders | Judging how good the defences are |
| **[CIS Controls 8.1](https://www.cisecurity.org/controls/v8-1)** | A ranked list of practical safeguards | Tell a small or mid-size firm what to do first | A board discussion |
| **[MITRE ATT&CK](https://attack.mitre.org/resources/updates/)** (version 20, October 2026) | A catalogue of how attackers behave | Test what monitoring can and cannot see | Strategy or budgets |
| **[Zero trust, NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)** (2020) | A design idea: check every request, trust no network | Set direction for access and networks | A shopping list |

**A good assessment uses two of them:** NIST CSF for the overall picture, CIS or ATT&CK for the detail underneath. Score today, agree a target **by function**, and cost the gap. The target should not be the top score everywhere. A food wholesaler does not need a bank's monitoring.

**Common slip:** averaging the scores. A company at 4 on protection and 1 on recovery is not "at 2.5". It is a company that cannot restart.

## Measures that help and measures that mislead

| Measure | What it tells you | Watch for |
|---|---|---|
| **Time to detect** | How long an attacker goes unseen | Definitions differ widely. See below |
| **Time to contain or restore** | How long the pain lasts | Contained is not the same as back in business |
| **Time to fix serious weaknesses** | Speed of the basics | Averages hide the old server nobody owns |
| **Coverage** | Share of devices, accounts and suppliers actually monitored | The best first question. Unknown devices are not in the total |
| **Restore test result** | Whether backups work | "Backup succeeded" is not a restore |
| **Attacks blocked** | Almost nothing | A large number looks impressive and means little |

**Two honest reports, two very different numbers.** Google's Mandiant team found that attackers were present for a median of [14 days](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026) before discovery in the cases it investigated in 2025. IBM reports a mean of 183 days to identify a breach and 64 more to contain it. One is a median from one firm's cases. The other is a mean from a survey. Both can be right. Compare a client only with a figure measured the same way.

**Prefer the median, and show the worst case beside it.** Ten incidents `[ILLUSTRATIVE]`: eight found in 2 days, one in 30, one in 300.

```calc
Mean days to detect: (8 × 2 + 30 + 300) ÷ 10 = 34.6
```

The median is 2. Neither number shows the real story, which is the one attacker who stayed for ten months.

**Alert volume is an operations problem.** Treat the monitoring team like any other queue.

```calc
Hours of work a day, 900 alerts at 12 minutes: 900 × 12 ÷ 60 = 180
Analysts needed at 6.5 useful hours: 180 ÷ 6.5 = 27.7
After removing 70% of false alarms: 27.7 × (1 − 70%) = 8.3
```

Hiring looks like the answer. Tuning the rules is worth twenty people.

## Run it yourself, buy it, or share it

A monitoring centre must be staffed every hour of the year. That is the fact that decides most of these cases. Pay uses the US median for security analysts, [$129,180 in May 2025](https://www.bls.gov/ooh/computer-and-information-technology/information-security-analysts.htm). Everything else is `[ILLUSTRATIVE]`.

```calc
Hours to cover one seat all year: 24 × 365 = 8,760
Working hours per analyst: 220 × 7.5 = 1,650
Analysts per seat: 8,760 ÷ 1,650 = 5.3
Analysts for two seats: 2 × 5.3 = 10.6
Cost per person with 30% on-costs: 129,180 × 1.3 = 167,934
In-house, 11 analysts plus 3 leads and engineers, and $900,000 of tools: 14 × 167,934 + 900,000 = 3,251,076
Bought in for 5,000 devices at $14 a month, with 3 people kept: 5,000 × 14 × 12 + 3 × 167,934 = 1,343,802
Devices at which the two cost the same: (3,251,076 − 503,802) ÷ (14 × 12) = 16,353
```

Below about 16,000 devices, buying is cheaper here. Above it, scale starts to favour running it yourself, although the in-house team would grow too.

| Choose | When |
|---|---|
| **In-house** | Very large, or systems so unusual that outsiders cannot judge them, or law or secrecy requires it |
| **Managed service** | Most mid-size firms, and nights and weekends for larger ones |
| **Shared** | You keep decisions, knowledge of the business and threat hunting. The provider watches and filters |

**What cannot be outsourced:** deciding what matters, permission to shut a system down, and responsibility to regulators and customers.

**In the contract, ask:** What may you switch off without calling us? How quickly will a person, not a machine, respond? Who owns the logs and detection rules when we leave? What is excluded in a major incident? How many clients does each analyst watch?

## How a managed security provider makes money

One seat needs more than five analysts, but it can watch many customers. The whole business is sharing that cost. `[ILLUSTRATIVE]` provider with 120 customers:

```calc
Yearly revenue at $10,000 a month each: 120 × 10,000 × 12 = 14.4M
Analysts: 40 × 120,000 = 4.8M
Software and data at 30% of revenue: 14.4M × 30% = 4.32M
Gross margin: (14.4M − 4.8M − 4.32M) ÷ 14.4M = 36.7%
Gross margin if automation cuts analysts to 28: (14.4M − 28 × 120,000 − 4.32M) ÷ 14.4M = 46.7%
```

**What moves profit:**
- **Customers per analyst.** Common tools and common rules raise it. Letting every customer keep its own tools destroys it.
- **Data volume.** Many contracts have a fixed fee while data costs grow. Price by volume, or cap it.
- **First-year cost.** Connecting a customer can use up most of the first year's margin, so length of stay matters.
- **What is sold on top.** Response, testing and advice carry better prices than monitoring.

**When valuing one,** separate resold software from service revenue. Resale adds sales but little margin. Check the share of customers on standard tools, renewals by age of contract, and whether one incident could hit many customers at once.

## Zero trust without the slogan

The old design trusted anyone inside the office network. That fails when staff work anywhere and systems sit in the cloud. Zero trust checks the person, the device and the request each time, and gives the least access that works.

**A sensible order:**

1. One identity system, with strong log-ins.
2. A list of devices, and a rule that unhealthy ones cannot connect.
3. Access to single applications in place of the whole network.
4. Walls between groups of systems, starting with the most valuable.
5. Continuous checks and records.

Steps 1 to 3 bring most of the benefit and are visible to users within a year. Step 4 is slow, because nobody has a full map of which systems talk to each other.

**Frame it as an operating change.** Old applications, exceptions for senior people and badly kept lists of staff are what stop it. Count the applications moved, not the products bought.

## Factories, utilities and hospitals

Systems that run machines are called operational technology, or OT. They break the habits of office security.

| Question | Office systems | Machines and plants |
|---|---|---|
| **First priority** | Keep data private | Keep people safe, then keep running |
| **Life of equipment** | 3 to 5 years | 15 to 30 years |
| **Repairing weaknesses** | Weekly or monthly | At a planned stop, perhaps once a year, with the maker's agreement |
| **Scanning the network** | Routine | Can crash old equipment. Watch passively first |
| **Who is in charge** | IT | Plant engineering |

[NIST SP 800-82](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf) is the usual guide. The practical order is: find out what is connected, separate plant from office, control how equipment makers dial in, keep copies of machine settings, and practise running by hand.

**Many plant stoppages start in the office network.** The company stops production because orders and shipping are down, or because it is not sure the plant is clean. That is why separation comes first.

## When an attack happens

| Time | Decisions | Common mistake |
|---|---|---|
| **First hours** | Name one leader. Bring in lawyers and the insurer. Isolate, keep evidence, move to phones or a separate chat | Wiping machines and losing the evidence |
| **Day 1 to 3** | Is the attacker still inside? Which services come back first? Which reports are due? | Restoring into a network the attacker still controls |
| **Day 3 to 14** | Restore in business order. Tell customers what is known | Promising a date too early |
| **Weeks 2 to 8** | Rebuild identity systems, close the way in, settle claims | Going back to how things were |
| **After** | Review within a month, with owners and dates | A review that blames one employee |

**Restore in business order.** IT teams tend to bring back what is easiest. Ask instead: what lets us take money, ship goods, pay staff and stay safe? Identity systems nearly always come first, because nothing else works without them.

**Paying a ransom** is a legal and business decision for the board, taken with counsel. Payment may be banned if the group is under sanctions. It does not guarantee working keys or silence. Good backups turn it from a necessity into a choice.

**The adviser's role is usually running the room:** one list of decisions, one timeline, one source of facts, two short meetings a day. Technical investigators, lawyers and communications each need a lead. See `situation-room-facilitation.md`. [NIST SP 800-61, revision 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) (April 2025) sets out good preparation.

## Cyber insurance

US premiums were [$9.46B in 2025](https://content.naic.org/sites/default/files/2026-report-cybersecurity-insurance-market.pdf), up 3.5% after a fall in 2024. Policies grew 33% and claims 20%. The loss ratio, claims and defence costs as a share of premium, rose to 53% from 49%, while prices fell for an eighth quarter in a row.

**What this means for a buyer:** it is a good time to improve terms. Rising claims suggest that this will not last.

- Insurance pays money. It does not bring systems back.
- Check the waiting period before lost income is covered, the limit for attacks through a supplier, and exclusions for war and for poor maintenance.
- Answer the application truthfully. A claim can fail if the form said strong log-ins were everywhere and they were not.
- Use the insurer's questions as a free list of what matters.

**Decide the limit from the loss estimate,** not from what similar companies buy. Keep small losses, insure the ones that hurt, and check that the worst case is survivable after the limit runs out.

## The law, December 2026

A guide to the questions, not legal advice. Confirm with counsel in each country.

| Rule | Who | Main points and position when checked |
|---|---|---|
| **EU: [NIS2](https://digital-strategy.ec.europa.eu/en/policies/nis2-directive)** | Medium and large firms in listed sectors, including energy, transport, health, food and digital services | National laws were due by 17 October 2024 and several countries were late. [Early warning in 24 hours, notice in 72 hours, final report in a month](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32022L2555). [Top fines of at least €10M or 2% of world sales](https://www.springlex.eu/en/packages/nis2/nis2-directive/article-34/) for essential firms, €7M or 1.4% for important ones. Management must approve the measures and can be held liable. Simpler rules were proposed on 20 January 2026 |
| **EU: [DORA](https://www.eiopa.europa.eu/digital-operational-resilience-act-dora_en)** | Banks, insurers, investment firms and their technology suppliers | Applies since 17 January 2025. First report [within 4 hours of classing an incident as major](https://www.springlex.eu/en/packages/dora/rts-ir-regulation/article-5/), and within 24 hours of learning of it. Suppliers must be listed in a register. [19 are named as critical](https://eba.europa.eu/publications-and-media/press-releases/eba-eiopa-and-esma-designate-19-ict-third-party-providers-critical-based-their-2026-dora-designation) and overseen directly |
| **EU: [Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)** | Makers of products with software or connections | Since 11 September 2026, makers report weaknesses under attack within 24 hours. The main duties start in December 2027 |
| **US: [SEC rules](https://www.federalregister.gov/documents/2023/08/04/2023-16194/cybersecurity-risk-management-strategy-governance-and-incident-disclosure)** | Listed companies | Disclose a material incident within four business days of **deciding it is material**. Describe risk management and oversight every year. Trade groups have asked for repeal. No proposal to change it was found |
| **US: [CIRCIA](https://www.cisa.gov/topics/cyber-threats-and-advisories/information-sharing/cyber-incident-reporting-critical-infrastructure-act-2022-circia)** | Critical infrastructure | The final rule is not out, so its reports are not yet required. The proposal asks for 72 hours for incidents and 24 hours for ransom payments |
| **US: health data** | Hospitals, insurers and their suppliers | The existing HIPAA security rule applies. A stricter version proposed in January 2025 is [now expected in July 2027](https://www.alston.com/en/insights/publications/2026/07/hhs-delays-hipaa-security-rule-2027) at the earliest |
| **US: defence suppliers** | Contractors handling defence information | Outside certification under CMMC was [suspended in July 2026](https://www.hklaw.com/en/insights/publications/2026/07/dow-suspends-cmmc-phase-ii-requirements). Self-assessment and the security standard behind it still apply |
| **UK** | Essential services, and now data centres and managed service providers | A bill widening the current rules has passed Parliament and was [awaiting royal assent](https://www.cliffordchance.com/briefings/2026/12/the-uks-expanded-cyber-resilience-regime-takes-its-final-shape-are-you-ready.html) on 22 December 2026. Many details will follow in later rules |
| **India** | All companies, data centres and service providers | [Report listed incidents to CERT-In within 6 hours](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf) of noticing. Keep system logs for 180 days |

**The useful deliverable** is one page: every report the client would owe, the clock, what starts the clock, who signs, and a draft of each. A group working in five countries can owe a first report in 4, 6 and 24 hours for the same event. The clocks start at different moments: noticing, classifying, or deciding that it is material.

## The board and the security chief

**What a board should be able to answer:**

1. Which three events could stop the company, and for how long?
2. How long would recovery take, and when did we last prove it?
3. Which suppliers could take us down with them?
4. What risk have we chosen to accept, and who signed?
5. Are we spending on the largest risks, or on the latest news?

**A one-page report** beats a dashboard: the three scenarios, trend in coverage and restore tests, exceptions past their date, decisions needed. Leave out counts of attacks blocked.

**Where the security chief reports** matters less than two rights: to speak to the board without a filter, and to see all technology spending. Reporting to the head of IT works until security and delivery dates conflict. Agree in advance who decides then.

**Budget as a share of IT spending** is a weak target. It rewards a bloated IT budget and says nothing about risk. Use it only as a first check.

## Security in a deal

Security findings affect a deal in four ways: price, terms, timing and whether to go on.

**Turn findings into money.** One-off repairs reduce the price once. Running costs reduce profit every year, so they count at the multiple. `[ILLUSTRATIVE]`

```calc
One-off repair and rebuilding: 5M + 3M = 8M
Value lost to $1.5M a year of extra running cost, at 12 times profit: 1.5M × 12 = 18M
Total effect on value: 8M + 18M = 26M
```

Teams argue about the $8M and forget the $18M.

**Before signing:** past incidents and how they were found, who has administrator access, result of the last restore test, unsupported systems, customer contracts with security promises, open questions from regulators, and insurance history. Ask to see evidence. "No incidents known" from a company without monitoring tells you nothing.

**Between signing and closing:** the target is exposed and distracted. Agree the right to be told of incidents, and look for intruders before the networks are joined.

**After closing:** do not connect the networks on day one. Joining them gives an attacker inside the target a path to the buyer.

**Protection in the contract:** a specific promise to cover past breaches, money held back, and a longer claim period, because a breach may surface long after closing. See `spa-deal-terms-benchmarking.md` and `due-diligence-deep-dive.md`.

## Typical projects

| Project | Question answered | Output |
|---|---|---|
| **Maturity review** | How good are we, and how good should we be? | Score by function, target, costed plan |
| **Risk in money** | Which risks deserve the next dollar? | Three to five loss scenarios with ranges |
| **Monitoring model** | Run, buy or share? | Cost comparison, service terms, transition plan |
| **Tool clean-up** | Why do we own 60 products? | Overlaps, contracts to end, savings |
| **Recovery readiness** | How fast can we restart? | Business order of recovery, tested restore, gaps |
| **Rules programme** | What do NIS2 and DORA require of us? | Scope by legal entity, gaps, reporting calendar |
| **Deal review** | Is there a problem, and what is it worth? | Findings in money, terms, plan for day one |
| **After an incident** | What must change? | Causes, decisions, funded plan |

**Tool clean-up often pays for the rest.** Large companies tend to own many overlapping products because each incident led to a purchase. Ending overlaps can fund the basics without new money.

## Case interview angles

**1. "Our security budget is $20M. Is it too much?"** Ask what it protects and what is left uncovered. Split it into people, tools and services, then into the six functions. The usual finding is heavy spending on protection and little on recovery. The answer is rarely "more" or "less". It is "move $3M".

**2. "Should we outsource monitoring?"** Lead with the staffing sum for one round-the-clock seat. Then compare quality, control and exit. The trap is comparing the fee with today's team, which works office hours only.

**3. "A hospital group is locked out of its systems."** Safety first: diverting patients, paper records, medicine checks. Then containment, restore order, reports and communication. A candidate who starts with the ransom has missed the patients.

**4. "Should a telecom company enter managed security?"** It has customers, billing and network data. It lacks analysts and trust as an adviser. Size it from existing business customers, test willingness to pay, and consider buying a small provider for its people. Watch margin: a low-price bundle attracts customers with the most alerts.

**5. "How many security analysts does a bank with 40,000 staff need?"** Build from seats, not from staff numbers: seats at each hour, 5.3 people for each round-the-clock seat, then engineers, identity, testing and risk. Check the total against staff numbers at the end.

## Traps

- **Treating compliance as security.** Rules set a floor and look backwards.
- **Multiplying two guesses and showing three decimals.** Give a range and the break-even point.
- **Using the average breach cost as the client's exposure.**
- **Counting risk reduced twice,** when several projects claim to stop the same attack. Apply them one after another to what is left.
- **Forgetting suppliers.** A perfect programme can still be stopped by one payroll provider.
- **Bringing office habits into a plant.** A security scan can stop a production line.
- **Recommending tools before people.** Every product needs someone to answer it.
- **Naming a culprit too early.** Attribution is slow and may be wrong.
