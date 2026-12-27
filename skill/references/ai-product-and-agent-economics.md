# AI Products and Agents: Design and Economics

How to decide what kind of AI system a task needs, what each finished task really costs, how much freedom to give it, and how to tell whether it works. For strategy, governance and rollout, use `genai-enterprise-strategy.md`.

Worked figures are `[ILLUSTRATIVE]` and machine-checked. Prices and evidence are dated December 2026. Check current prices before using them.

## Contents
- [Start with the task](#start-with-the-task)
- [Four ways to build it](#four-ways-to-build-it)
- [Cost per completed task](#cost-per-completed-task)
- [What drives the bill](#what-drives-the-bill)
- [Prices, December 2026](#prices-december-2026)
- [Knowing whether it works](#knowing-whether-it-works)
- [How much freedom to give it](#how-much-freedom-to-give-it)
- [How these systems fail](#how-these-systems-fail)
- [Charging for an AI product](#charging-for-an-ai-product)
- [Business case checklist](#business-case-checklist)
- [Interview questions](#interview-questions)

## Start with the task

Five questions settle most designs:

1. **What is one finished task?** "An invoice posted correctly", not "an invoice read".
2. **What does it cost today,** including mistakes and rework?
3. **Can someone tell quickly whether the result is right?** If not, you cannot measure or control it.
4. **What does a mistake cost,** and can it be undone?
5. **Do the steps vary?** If you can write them down, you do not need an agent.

## Four ways to build it

| | Rules or script | Single model call | Model with retrieval | Agent |
|---|---|---|---|---|
| **What it does** | Follows fixed steps | Reads an input, returns an output | Finds relevant documents, answers from them | Chooses its own steps and uses tools until done |
| **Good for** | Stable, structured work | Sorting, extracting, drafting, summarising | Questions about your own documents | Work where the next step depends on the last |
| **Weak at** | Anything unexpected | Facts it was not given | Questions needing every document at once, or totals | Tasks where errors are costly and hard to see |
| **Cost per run** | Almost nothing | Low and steady | Low to medium | Highest and least predictable |
| **To test** | Check the rules | Compare with labelled examples | Check retrieval and answer separately | Check the end result, the steps and the limits |

**Rule:** use the leftmost option that does the job. Move right only when a test shows that the simpler one falls short.

Two in-between designs are often best:
- **Fixed sequence.** Code runs the steps, and a model handles the one or two that need reading or judgement.
- **Rules first.** A script takes the easy cases, and a model takes the rest.

**Do sums in code.** Language models read well and add up badly. In one model vendor's published test (2026), a model answered 7 of 25 questions about a 1,862-row table correctly when the table was pasted in. With the file and a code tool it got all 25, at about a twelfth of the cost.

## Cost per completed task

Price per call tells you little. Compare options on the cost of getting the task done properly:

> **Cost per task = system cost + share passed to people × cost of a person doing it + share wrong and unnoticed × cost of the mistake**

**Example.** A company handles 10,000 supplier invoices a month. A person costs $3.20 an invoice and gets 1% wrong. An unnoticed mistake costs $40.

| Option | System cost | Passed to a person | Wrong and unnoticed |
|---|---|---|---|
| Script | $0.01 | 45% | 0.5% of those it handles |
| Single call | $0.02 | 15% | 3% |
| Agent | $0.35 | 7% | 2% |

```calc
Person, including mistakes: 3.20 + 1% × 40 = 3.60
Script: 0.01 + 45% × 3.60 + 55% × 0.5% × 40 = 1.74
Single call: 0.02 + 15% × 3.60 + 3% × 40 = 1.76
Agent: 0.35 + 7% × 3.60 + 2% × 40 = 1.40
Script, then single call: 0.01 + 55% × 0.5% × 40 + 45% × 1.76 = 0.91
Script, then agent: 0.01 + 55% × 0.5% × 40 + 45% × 1.402 = 0.75
Gain a month from using the agent second: (0.912 − 0.751) × 10,000 = 1,610
```

**What it shows**
- The dearest option per run is cheaper per task than the cheapest one. Work passed to people and unnoticed mistakes both cost more than computing.
- Combining a script with a model beats either alone.
- The agent adds $1,610 a month to the best simple design. If it takes more than that to maintain, leave it out.
- Cutting unnoticed mistakes from 3% to 1% is worth $0.80 a task. Halving the price of the model is worth one cent.

**Check before relying on it:** the invoices left after the script are the harder ones, so the model may do worse on them than its average.

## What drives the bill

1. **Turns.** An agent usually sends the whole conversation again at every step, so cost grows much faster than the number of steps.
2. **Context.** Long instructions, tool descriptions and documents are paid for on every call.
3. **Output and reasoning.** Output costs about five times as much as input, and hidden reasoning counts as output.
4. **Retries and failures.** You pay for attempts, not successes.

**Example.** An agent starts with 8,000 tokens of instructions. Each step adds 1,500. Input costs $2 per million tokens. Text read again from a cache costs $0.10, and new text written to it costs $2.50.

```calc
Input for 10 steps: 10 × 8,000 + 1,500 × 45 = 147,500
Input for 20 steps: 20 × 8,000 + 1,500 × 190 = 445,000
Twice the steps, input multiplied by: 445,000 ÷ 147,500 = 3.0
Cost of 20 steps, no cache: 445,000 × 2 ÷ 1M = 0.89
Cost with 90% read from cache: 445,000 × (90% × 0.10 + 10% × 2.50) ÷ 1M = 0.15
```

**Ways to cut cost, in this order**

| Step | Effect | Risk |
|---|---|---|
| Reuse cached context: keep the fixed part first and unchanged | Often the largest saving for agents | None to quality |
| Send work that can wait in batches | Usually half price | Results may take up to a day |
| Remove unused tools, old results and repeated instructions | Moderate | Low, but test |
| Lower the reasoning effort setting | Large on easy tasks | Measure quality |
| Use a smaller model for easy cases | Large | Needs a reliable way to spot hard cases |
| Run cheaply, then redo only the failures at a higher setting | About 40% in one vendor's 2026 test, same pass rate | Works only if failures are detectable |

Set a limit on steps and spend for every run. A few runaway tasks can cost more than all the others.

## Prices, December 2026

Vendors sell a ladder of models. As an example, these are one vendor's public list prices, in dollars per million tokens. A million tokens is roughly 555,000 English words on these models.

| Model | Input | Output | Typical use |
|---|---|---|---|
| Claude Haiku 5.5 (prompts up to 100,000 tokens) | 0.10 | 0.50 | High-volume sorting and extraction |
| Claude Sonnet 5.6 | 2 | 10 | Everyday work where speed matters |
| Claude Opus 5.6 | 4 | 20 | Long, multi-step work |
| Claude Fable 5.2 | 8 | 40 | The hardest reasoning |

Batches are half price. Re-reading cached input costs 2.5% to 10% of the input price. Other large vendors publish similar ladders, and some models can be downloaded and run on your own machines, where you pay for hardware and staff instead.

**How to use this**
- The gap between top and bottom is about 80 times. Which model you use matters more than which vendor.
- Prices and names change every few months. Put them in one cell of the model, with a date.
- Compare on cost per completed task. A dearer model that needs fewer attempts can be cheaper.
- Test on your own tasks. Public rankings rarely match them.

## Knowing whether it works

1. **Collect real examples first,** including awkward ones. Fifty is enough to start. A few hundred can separate options that are far apart. Close options need more, as the calculation below shows.
2. **Write down what "correct" means** before looking at any output. Have two people mark the same 50. If they disagree often, the definition is the problem.
3. **Measure the baseline.** People make mistakes too, and "better than today" is usually the right bar.
4. **Mark by code where possible,** by people where it matters, and by a second model only after checking that it agrees with people.
5. **Report by group.** Language, customer type, difficulty. An average hides the group it fails.
6. **Run it on live work, without acting on it,** before launch. After launch, sample every week.
7. **Retest whenever the model, instructions or data change.**

**How many examples?** Small tests cannot separate similar options.

```calc
Examples per option to tell 85% from 90%: 16 × 87.5% × 12.5% ÷ 5%^2 = 700
Worst error rate that still fits 0 mistakes in 300: 3 ÷ 300 = 1%
```

No failures in 300 tries does not mean no failures. The true rate could still be about 1%, or 100 in every 10,000.

**Measure these in use:** share finished without a person, share wrong, repeat contacts within a week, cost per completed task, time to finish and complaints. "Conversations closed" is not a result.

## How much freedom to give it

| Level | The system | People | Fits when |
|---|---|---|---|
| 1. Suggests | Offers information | Do the work | New, or mistakes are serious |
| 2. Drafts | Prepares the action | Approve each one | Checking is much faster than doing |
| 3. Acts within limits | Acts below a set value | Handle exceptions, review samples | Mistakes are small, visible and reversible |
| 4. Acts alone | Acts and reports | Audit and set policy | Long record of good results, limited damage |

**Set limits with numbers.** Approve by hand only when the expected loss is larger than the cost of checking. Here a refund agent is wrong 1.5% of the time and a check costs $1.90.

```calc
Small refunds, loss without checks: 4,000 × 1.5% × 28 = 1,680
Small refunds, cost of checking all: 4,000 × 1.90 = 7,600
Large refunds, loss without checks: 120 × 1.5% × 900 = 1,620
Large refunds, cost of checking all: 120 × 1.90 = 228
Refund size where checking starts to pay: 1.90 ÷ 1.5% = 127
```

Let it pay small refunds alone and send those above about $130 to a person. Then watch for people learning to ask for $129.

**Controls every agent needs**
- Its own identity and the least access that works. Read access first.
- Limits on value, number of actions, steps and spend.
- Approval before anything that cannot be undone and is above the limit you set: large payments, deletions, contracts, sensitive messages to customers.
- A record of what it did and why, and a quick way to stop it.
- A named person who answers for the result.

## How these systems fail

| Failure | What it looks like | Response |
|---|---|---|
| **Errors add up** | Each step looks fine, the end result is wrong | Fewer steps, and checks in between |
| **Confident invention** | A plausible fact with no source | Require sources, and allow "I don't know" |
| **Wrong document found** | Correct reading of an old or irrelevant file | Test retrieval alone, and remove outdated files |
| **Hidden instructions** | An email or web page tells the agent what to do | Treat outside text as data, limit access, approve risky actions |
| **Good score, bad result** | The measure rises while customers return with the same unsolved problem | Measure the outcome, not the activity |
| **People stop checking** | Approval becomes a click | Ask for approval only where it matters, and add known mistakes to test the checkers |
| **Quiet change** | Quality slips after a model or data update | Fix versions, retest, sample weekly |
| **Runaway cost** | A few tasks loop for hours | Limits on steps and spend |

```calc
Ten steps at 95% each: 95%^10 = 60%
Ten steps at 99% each: 99%^10 = 90%
```

**The dangerous combination** is an agent that can read private data, read text from outsiders and send things out. Together these allow data to be stolen by a hidden instruction. Remove one of the three.

## Charging for an AI product

Every use costs money, so an AI product's margin depends on how much customers use it.

| Unit | Good | Bad |
|---|---|---|
| Per user | Simple to budget | Heavy users can cost more than they pay |
| Per use | Cost and income move together | Customers hold back |
| Per result | Matches value | Seller carries quality risk, and "result" must be defined |
| Base fee with an allowance | Predictable, still grows | Needs clear limits |

**Example.** A plan costs $30 a user. Most users cost $4 a month to serve. One in ten costs $95.

```calc
Average cost per user: 90% × 4 + 10% × 95 = 13.10
Margin on the plan: 1 − 13.10 ÷ 30 = 56%
Margin with heavy use capped at $40: 1 − (90% × 4 + 10% × 40) ÷ 30 = 75%
```

Look at the heaviest tenth of users before setting the price. Practice cases: C5 and C6 in `case-bank-worked.md`.

## Business case checklist

- [ ] One finished task is defined, and today's cost includes mistakes
- [ ] A simpler design was tested first
- [ ] Benefit counts only tasks truly finished without help
- [ ] Checking time, upkeep, evaluation and training are included as costs
- [ ] Saved hours have a destination: fewer hires, more output or less overtime
- [ ] Limits, approvals and the owner are named
- [ ] A bad month is modelled: half the success rate, twice the AI cost per task
- [ ] There is a stop rule with a date

## Interview questions

**"Should we use an agent for this?"** Ask whether the steps can be written down. If yes, use a script with a model for the reading. If no, ask what a mistake costs and whether anyone would notice.

**"Our AI costs doubled while usage grew 30%. Why?"** Split cost into tasks × attempts per task × tokens per attempt × price per token. Longer conversations and a broken cache are the usual causes. Check whether a change of instructions came first.

```calc
Growth in cost per task: 2.00 ÷ 1.30 − 1 = 54%
```

**"The model is 92% accurate. Is that good enough?"** Compared with what, on which cases, and at what cost per mistake? For film suggestions, yes. For drug doses, no. Ask for today's human rate and for the worst group.

**"How would you launch it?"** Run it silently beside people, then draft with approval, then act alone below a limit. Move up a level only when the numbers from the last one hold for a set period.

More practice: U5 in `case-bank-unconventional.md`, case 7 in `product-rca-casebank.md` and the runs in `ai-assisted-case-interview.md`.
