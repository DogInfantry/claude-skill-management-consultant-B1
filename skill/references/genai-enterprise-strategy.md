# AI Strategy for Companies

How to choose where AI is worth using, get it past the pilot, pay for it sensibly and stay inside the law. For designing one AI product and its cost per task, use `ai-product-and-agent-economics.md`. For running people and AI together, use `ai-orchestration.md`.

Worked figures are `[ILLUSTRATIVE]` and machine-checked. Facts about models, laws and surveys were checked in December 2026 and change quickly. Look them up again before using them with a client.

## Contents
- [The short version](#the-short-version)
- [Where companies are](#where-companies-are)
- [What the evidence says](#what-the-evidence-says)
- [Choosing use cases](#choosing-use-cases)
- [From pilot to daily use](#from-pilot-to-daily-use)
- [Retrieval, fine-tuning and long context](#retrieval-fine-tuning-and-long-context)
- [Choosing models and vendors](#choosing-models-and-vendors)
- [Build, buy or partner](#build-buy-or-partner)
- [The business case](#the-business-case)
- [Governance](#governance)
- [The law, December 2026](#the-law-december-2026)
- [Agents: what changes](#agents-what-changes)
- [Organisation and people](#organisation-and-people)
- [A first-year plan](#a-first-year-plan)
- [Questions for a board](#questions-for-a-board)
- [Typical projects](#typical-projects)

## The short version

1. Access to good models is no longer an advantage. Everyone can buy them.
2. Value comes from redesigning a piece of work, not from adding a tool to the old one.
3. Pick three to five uses, finish them and stop the rest.
4. Count only work truly completed, net of checking and running cost.
5. Decide who answers for the result before launch.

## Where companies are

| Stage | Looks like | Main risk | Move on when |
|---|---|---|---|
| **Trying** | Many experiments, general assistants for staff | Enthusiasm mistaken for value | A few uses have an owner, a baseline and a target |
| **Scaling** | A few uses in daily work | Every pilot stuck on the same data, security and legal questions | Shared answers exist and results show in the accounts |
| **Redesigning** | Whole processes, roles and prices rebuilt | Change outruns people and controls | It is simply how the work is done |

Most large companies are between the first two. In a large global survey in mid-2026:
- 40% of companies with over $1 billion in sales said they were scaling agents, up from 27% a year before.
- 80% of respondents said AI had made them more productive.
- Only about 37% saw any effect on operating profit, no better than the year before.
- About 6% credited AI with at least 5% of operating profit.

These are people's own estimates, not audited results. The gap between "more productive" and "more profitable" is the centre of most AI strategy work.

## What the evidence says

Controlled studies are more useful than vendor claims. They agree that gains are real, uneven and hard to feel.

| Setting | Finding | Lesson |
|---|---|---|
| Customer support, about 5,200 agents (published 2025) | 15% more problems solved per hour. Large gains for new staff, little for the best | AI spreads the habits of good performers |
| Software, three company trials, about 4,900 developers | About 26% more tasks finished a week, with a wide margin of error | Real, but do not plan on the exact figure |
| Software, 16 experts on their own code (2025) | 19% **slower**, while believing they were faster | Feeling faster is not evidence |
| Follow-up to that trial (early 2026) | Unclear, partly because many developers would not work without AI | Results date quickly, so measure your own |

**Use this way:** treat an outside number as a reason to test, never as the benefit in the business case.

## Choosing use cases

Score each idea for **value** and **feasibility**.

**Value** is yearly money: hours that can really be released, extra sales at contribution margin, losses avoided. Not a percentage of something small.

**Feasibility** has five tests:
1. Is the information available and reasonably clean?
2. Can someone tell quickly whether the output is right?
3. What does a mistake cost, and can it be undone?
4. Does it fit into the tools people already use?
5. Does the team want it, and is there an owner?

| | Easy | Hard |
|---|---|---|
| **High value** | Do now | Break into steps. Fix the data first and give it an honest timetable |
| **Low value** | Let teams use standard tools. No project team | Do not fund |

**Good early candidates:** high volume, lots of text, costly experts doing routine reading, output that is easy to check, mistakes that are easy to reverse. Sorting requests, first drafts, search across policies, document comparison, test writing.

**Poor early candidates:** rare decisions, no record of what "right" looked like, serious harm if wrong, or a process that should simply be removed.

**Common slip:** choosing the use that makes the best demonstration.

## From pilot to daily use

Pilots stall for ordinary reasons, and they are predictable.

| In the pilot | In real use | Prepare by |
|---|---|---|
| Clean, chosen examples | Messy ones | Testing on last month's real cases |
| Keen volunteers | Everyone | Training, and a reason to change |
| Everything checked by hand | Nobody has time | Deciding what is checked, and by whom |
| Cost ignored | Cost grows with use | A cost per completed task and a spending limit |
| Security waived | Security blocks it | Settling access and data rules once, for all uses |
| No owner | No budget | Naming a business owner before the pilot starts |

**Set the decision in advance.** Before a pilot, write down the measure, the level that means "go", the date and who decides. Run it beside a group working the old way. If the result falls short, stop or change it. Do not extend it.

**Limit the number.** Three to five at once is enough for most companies. Shared blockers, such as access to data, are solved once and reused.

## Retrieval, fine-tuning and long context

Three ways to give a model your own knowledge:

| | What it is | Use for | Not for |
|---|---|---|---|
| **Long context** | Put the documents in the request | A few documents, one-off work | Thousands of documents, or very frequent use |
| **Retrieval** | Search first, then answer from what is found | Large or changing collections, answers that need a source | Totals and counts across everything |
| **Fine-tuning** | Train a model further on your examples | Fixed style, narrow sorting tasks at high volume | Adding facts, or anything that changes |

Leading models now accept around a million tokens at once, roughly 1,000 pages of text. When your documents fit, long context is the simplest first test. It does not remove the need to choose what to include, because extra material costs money and can distract.

**If retrieval gives poor answers, check the search first.** Collect 50 real questions, mark the document that holds each answer, and measure how often it is found. Try plain keyword search as a baseline. Remove outdated files. Only then change the model.

## Choosing models and vendors

**Do not write model names into the strategy.** They change several times a year. Write the method.

1. Define the task and collect 50 to 200 real examples. This is enough to drop weak models, but not to separate two that are close.
2. Test two or three models from different price levels, not five of the best.
3. Compare on cost per completed task, speed and worst errors.
4. Check the terms: where data is processed, how long it is kept, whether it is used for training, how long the model will be available.
5. Keep the test, and run it again when a new model appears.

| Route | For | Against |
|---|---|---|
| Vendor's own service | Newest features first | Another supplier to approve |
| Through your cloud provider | Existing contract, billing and controls | Some features and models arrive later |
| Open models on your own machines | Control, and use without a network connection | You run it, staff it and keep it current |

**Lock-in** comes less from the model than from what surrounds it: prompts, tools, tests and data connections. Own your examples and tests, and changing model takes weeks rather than months.

Current example prices: `ai-product-and-agent-economics.md`.

## Build, buy or partner

| Choose | When |
|---|---|
| **Buy a finished product** | Many companies share the problem, such as support, coding, meeting notes or contract review |
| **Build on a bought model** | It depends on your data or process, and doing it better wins customers |
| **Partner** | You lack people for now. Keep the tests, data and design decisions in your own hands |
| **Train your own model** | Almost never. Only with unique data, very large scale and a reason no bought model can serve |

Before signing for a product, ask for a trial on your cases, the price at three times today's use, how to get your data out, and what happens when the underlying model changes.

## The business case

**Net saving = tasks truly completed × (cost by a person − cost by AI) − AI cost of tasks passed on − cost of checking and unnoticed mistakes − fixed cost**

"Handled" means the AI touched it. "Solved" means no person was needed.

```calc
Requests handled a month: 60,000 × 50% = 30,000
Saved on those solved, at $6 human and $0.60 AI: 30,000 × 70% × (6 − 0.6) = 113,400
AI cost of those passed on: 30,000 × 30% × 0.6 = 5,400
Net a month after a $25,000 platform fee: 113,400 − 5,400 − 25,000 = 83,000
Headline claim: 30,000 × 6 = 180,000
```

The real saving is under half the headline, before checking and mistakes, which this example leaves out. Estimate both and subtract them. The saving becomes cash only when staffing or contracts change.

**Saved minutes are not money.** A tool saves 500 salespeople 30 seconds on each of 50 emails a day. The headline is large.

```calc
Hours saved a year: 500 × 50 × 250 × 30 ÷ 3,600 = 52,083
Headline value at $60 an hour: 52,083 × 60 = 3,124,980
Minutes saved per person a day: 50 × 30 ÷ 60 = 25
Value if a quarter of the time becomes selling: 3,124,980 × 25% = 781,245
```

Twenty-five minutes a day disappears unless someone decides what it is for. Agree that first: more calls, fewer hires, or no overtime.

**Costs people forget:** checking, connecting to old systems, evaluation, training, support, retesting when models change, and the old system running alongside for a while.

**Test the case** at half the success rate and twice the AI cost per task. If it still pays, go ahead. Practice: U5 in `references/case-bank-unconventional.md` and case 7 in `references/product-rca-casebank.md`.

## Governance

Good governance makes safe uses fast. Sort by risk, not by technology.

| Risk | Examples | Route |
|---|---|---|
| **Low** | Internal drafts, public information | Standard rules, no approval |
| **Medium** | Customer-facing, or personal data, with a person deciding. Small, reversible actions within a set limit | Short review against a checklist, answer within days |
| **High** | Hiring, credit, health, safety, or acting without a person where the harm is large or cannot be undone | Full review: tests by group, human oversight, records, named executive |
| **Not allowed** | Banned by law or by company values | Published list |

**Keep for every use in production:** owner, purpose, data used, model and version, test results, limits, who checks, how to complain and how to switch it off.

A small group from law, security, data and the business should decide weekly. If approval takes a quarter, people will use private accounts instead, which is the larger risk.

## The law, December 2026

A guide to the questions, not legal advice. Confirm with counsel in each country.

| Place | Position when checked |
|---|---|
| **European Union** | The AI Act applies in stages. Bans on certain uses: since February 2025, with two more added on 2 December 2026. A duty to support staff AI literacy: since February 2025, made lighter in July 2026. Duties on makers of general-purpose models: since August 2025. Transparency duties, such as telling people they are dealing with AI: since August 2026, and since 2 December 2026 for marking content from systems that were already on sale. A 2026 amendment moved most **high-risk** duties to **2 December 2027**, and to **2 August 2028** for AI built into regulated products |
| **EU privacy law** | GDPR still applies. People have rights over decisions made only by machine that seriously affect them |
| **United States** | No general federal AI law. The 2023 federal order on AI was withdrawn in January 2025. A December 2025 order challenges state AI laws, but they stay in force unless a court or Congress acts, so check each state |
| **US banks** | New guidance on model risk replaced the 2011 version in April 2026. It leaves generative and agentic AI outside its scope, so banks must set their own controls |
| **India** | No general AI law. Platforms must label AI-made content under rules in force since February 2026. Most duties under the data-protection law apply from May 2027 |

**What to do with this:** list your AI uses, mark the high-risk ones, and use the extra time in Europe to prepare. Do not treat a later date as permission to skip testing.

## Agents: what changes

An assistant answers. An agent acts: it uses tools, takes several steps and changes things in other systems. That raises three new questions.

1. **What may it do alone?** Set limits by value and by whether the action can be undone.
2. **Whose access does it use?** Give it its own identity with the least access that works.
3. **What can it read?** Text from outside may contain instructions meant to mislead it.

Start where steps vary, results can be checked and actions can be reversed. Levels of freedom, limits and failure types are in `ai-product-and-agent-economics.md`.

## Organisation and people

- **Business units own results.** A small central team provides access, security, shared tools and tests. A separate AI department with its own project list tends to produce demonstrations.
- **Each use needs three roles:** someone who knows the work, someone who builds, and someone who answers for the result. One person may hold two.
- **Teach by job.** An hour on a person's own tasks does more than a general course.
- **Tell people the truth about jobs.** If roles will change, say which, when and what help there is. Silence is read as bad news.
- **Protect learning.** If AI takes the junior work, decide how juniors will become experts.
- **Expect checking to fade.** People stop reading what is usually right. Rotate checkers and add known mistakes to test them.

## A first-year plan

| Period | Do | Finish with |
|---|---|---|
| **Month 1** | List ideas, set rules for data and tools, choose 3 to 5 uses | Owners, baselines, targets, decision dates |
| **Months 2 to 4** | Build and test beside the old way | Go, change or stop for each |
| **Months 5 to 8** | Roll out the ones that pass. Redesign the work around them | Result visible in unit cost, time or sales |
| **Months 9 to 12** | Reuse what was built. Start the next group | Savings in budgets, rules updated, next year's plan |

Stop a use if it misses its target twice, if nobody will own it, or if checking costs more than it saves.

## Questions for a board

1. Which three uses matter most, and what have they earned, net of cost?
2. Where is that money in the accounts?
3. What can our systems do without a person, and who approved it?
4. What is the worst mistake one could make, and how would we know?
5. What happens if our main vendor doubles its price or withdraws the model?
6. Which skills are we losing, and which are we building?

## Typical projects

| Project | Question answered | Output |
|---|---|---|
| **Opportunity review** | Where is it worth using AI? | Ranked uses with value, cost and owner |
| **Pilot rescue** | Why has nothing scaled? | Uses to stop, blockers to fix, one use finished |
| **Governance design** | How do we say yes quickly and safely? | Risk levels, review process, records |
| **Process redesign** | What would this work look like if we started now? | New process, roles, controls and business case |
| **Vendor choice** | Which product or model? | Test on own cases, terms, exit plan |
| **Operating model** | Who does what? | Central and local roles, skills, budget |
