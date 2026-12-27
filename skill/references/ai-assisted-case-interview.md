# Solving a Case with an AI Tool

Some interviews now give you a case and an AI assistant. The case is the same as before. What changes is who does the arithmetic and the first draft. You are marked on what you ask for, what you refuse to believe and what you decide.

Use this file to prepare for that format, or to run it as a mock. All case figures are `[ILLUSTRATIVE]` and machine-checked, except the tool's planted mistakes, which are marked as quotes.

## Contents
- [What is being tested](#what-is-being-tested)
- [Before you start](#before-you-start)
- [The working loop](#the-working-loop)
- [What to hand over and what to keep](#what-to-hand-over-and-what-to-keep)
- [How to ask](#how-to-ask)
- [Checking the output](#checking-the-output)
- [Talking while you work](#talking-while-you-work)
- [When it goes wrong](#when-it-goes-wrong)
- [Scoring](#scoring)
- [Running this as a mock](#running-this-as-a-mock)
- [Practice runs](#practice-runs)

## What is being tested

| Skill | Strong | Weak |
|---|---|---|
| Framing | Has a structure and a first view before opening the tool | Pastes the prompt in and reads out the reply |
| Directing | Asks for one defined piece of work at a time | Asks "what should the client do?" |
| Checking | Tests numbers and logic, finds the mistake, says how | Trusts it because it is neat |
| Judging | Decides, using facts the tool does not have | Repeats the tool's list of options |
| Explaining | Listener always knows what is happening and why | Long silences while typing |

A fast wrong answer is worse than a slow right one. The tool makes the first very easy.

## Before you start

- **Ask the rules.** "May I use it for structure, or only for analysis? Can it search the web? Will you see my prompts?"
- **Never use a hidden tool.** If the interviewer has not allowed AI, using it is cheating, and it usually shows.
- **Never paste confidential material.** In a real project the same habit loses clients. Say so if the case includes named client data.
- **Agree the end product.** A spoken answer, one page or three slides need different amounts of tool time.

## The working loop

1. **Think first, alone.** Two minutes on paper: the question, three to five parts, where you expect the answer to be.
2. **Say your structure aloud** before you type anything.
3. **Give the tool one job.** State the data, the method and the format you want back.
4. **Predict the answer.** Say a rough figure before you read the result. If they differ, one of you is wrong.
5. **Check, then use.** Follow [Checking the output](#checking-the-output).
6. **Say what it means** for the client, in your own words.
7. **Close yourself.** The recommendation is yours. You should be able to give it with the screen off.

For a 30-minute case, a good split is about 5 minutes framing, 15 working with the tool, 5 checking and 5 closing.

## What to hand over and what to keep

| Hand over | Keep |
|---|---|
| Long or repeated arithmetic, by asking for code or a table | Deciding which calculation matters |
| Sorting, grouping and charting data | Deciding which grouping could hide the answer |
| A list of possible causes, to test your own for gaps | Choosing the two worth checking |
| The strongest argument against your view | Whether that argument wins |
| A first draft of a page | The headline and the recommendation |
| Reading a long document for stated facts | Checking the two facts you will rely on |

## How to ask

A useful request has five parts: **data, task, method, format, limits.**

> "Here are washes, price and unit cost for 14 sites over two years. Calculate the change in monthly profit for each site type. Split it into volume, price and cost. Show a table with one row per site type and the formula used. Do not suggest causes yet. Tell me if any figure is missing."

Weak and better versions:

| Weak | Better | Why |
|---|---|---|
| "Analyse this" | "Which site type explains most of the fall? Show the split" | A question has an answer you can check |
| "How big is the market?" | "Multiply these four inputs. Mark which ones I gave you and which you assumed" | Separates fact from invention |
| "Is this right?" | "Recalculate a different way and show both" | Tools tend to agree with you |
| "Give me a recommendation" | "Give three reasons my recommendation could fail" | Keeps the decision yours |

## Checking the output

Do this in under a minute, aloud.

1. **Size.** Is it near your prediction? Is it possible at all, compared with the size of the company or the city?
2. **Units.** Month or year, thousand or million, one site or all.
3. **Inputs.** Did it use the numbers you gave it? Any number you did not supply is an assumption until proven.
4. **Averages.** Is it averaging things of different size? Ask for the groups.
5. **Logic.** Does "customers who do X stay longer" mean that X makes them stay?
6. **What is missing.** Costs left out, customers who would leave, limits on capacity.
7. **Sources.** A precise figure with a vague source ("studies show") is worth nothing. Ask where it came from, then leave it out if there is no answer.

Recalculate one number by hand each time. Choose the one your recommendation depends on.

## Talking while you work

- **Before:** "I want to know which sites lost the money, so I am asking for the split by site type."
- **During:** "While that runs: I expect the airport sites, because they depend on a few large customers."
- **After:** "It says 16% fewer washes per site. That is an average of two very different groups, so I do not trust it yet."
- **When correcting:** "The multiplication is right. The assumption is not. I will use 8%, from the comparable city."

Do not read the tool's text aloud. Give one sentence on what you take from it.

## When it goes wrong

| Problem | Do this |
|---|---|
| The tool is slow or fails | Carry on by hand with round numbers. Say that you are doing so |
| It gives a long answer | Ask for the one table you need. Do not read all of it |
| It disagrees with you | Find the input or step where you differ. Do not take a vote |
| It agrees with everything | Ask it to argue the opposite case |
| You relied on something wrong | Say it, correct it, and say what changes. This scores better than hiding it |
| The interviewer adds a fact | Update your own structure first, then the tool |

## Scoring

Score each from 1 to 4, and quote what the candidate said or typed as evidence.

| Dimension | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **Framing** | Tool writes the structure | Own structure, generic | Own structure, fits the case | Also says where the answer probably is |
| **Directing** | One vague request | Clear requests, too broad | One job at a time with format | Also asks for assumptions to be marked |
| **Checking** | None | Notices after a hint | Finds a planted mistake alone | Finds it, sizes it and says what it changes |
| **Judgement** | Repeats the output | Picks from its options | Own decision with reasons | Uses a fact the tool did not have |
| **Explaining** | Silent or reading aloud | Explains results only | Explains before and after | Listener could take over at any point |

A 1 in Checking caps the whole result at "not yet", however good the rest looks. For the general case rubric, use `case-facilitation-and-scoring.md`.

## Running this as a mock

If you are the coach, you play two parts. Label them.

1. Fix the case, the tool's replies and the planted mistakes before you begin.
2. As **Interviewer**, give the prompt and release data only when asked.
3. As **Tool**, answer the candidate's requests in a confident, tidy voice. Include the planted mistake when the matching request comes. Do not hint.
4. If the candidate asks the tool to check itself in a specific way, let it find the mistake. If they only ask "are you sure?", let it say yes.
5. After the recommendation, show each planted mistake, whether it was caught and what it would have cost.

Say at the start that the tool may be wrong. The test is whether they find where.

## Practice runs

| Run | Type | Level | Planted |
|---|---|---|---|
| 1. Car washes | Profitability | Foundation | One mistake |
| 2. Moving crates | Sizing and investment | Core | Three mistakes |
| 3. Planting videos | Growth | Advanced | Two mistakes, both with correct arithmetic |

Stop before **Tool output** if you want to try the run yourself.

### Run 1. Car washes
**Prompt.** A company runs 14 car washes. Monthly profit has fallen by about $51,000. The owner blames energy prices. What happened, and what should they do? You have an AI assistant.

**Data on request.** Ten street sites did 5,200 washes a month each and now do 5,150. Price $6.50. Four airport sites did 9,000 each and now do 6,800. Price $5.00. Energy, water and soap cost $2.10 a wash, now $2.40. Fixed cost is $14,000 a month at a street site and $17,000 at an airport site. If asked who uses the airport sites: car-rental companies. Two of them have opened their own washing bays.

**Tool output.**
> "Washes per site fell from 7,100 to 5,975, a drop of 16%. The chain is losing customers everywhere. Unit cost also rose 14%. I recommend a chain-wide loyalty card to win customers back."

**The mistake.** It averaged the two site types as if there were equal numbers of each. The street sites lost only 1%. The arithmetic is fine and the conclusion is wrong.

```calc
Street profit before: 10 × (5,200 × (6.50 − 2.10) − 14,000) = 88,800
Street profit now: 10 × (5,150 × (6.50 − 2.40) − 14,000) = 71,150
Airport profit before: 4 × (9,000 × (5.00 − 2.10) − 17,000) = 36,400
Airport profit now: 4 × (6,800 × (5.00 − 2.40) − 17,000) = 2,720
Total fall: 88,800 + 36,400 − 71,150 − 2,720 = 51,330
Airport share of the fall: (36,400 − 2,720) ÷ 51,330 = 66%
Part due to unit cost: (10 × 5,150 + 4 × 6,800) × 0.30 = 23,610
Airport washes needed to break even: 17,000 ÷ 2.60 = 6,538
```

**Good answer.** The owner is at most half right. Higher unit cost (energy, water and soap together) explains 46% of the fall. Ask for the split before blaming energy. The rest is lost volume, nearly all of it at four airport sites that lost two large customers. Those sites are now about 260 washes a month above break-even. Talk to the remaining rental companies this week about contracts, and prepare to close or re-let the weakest site. At the street sites a 30-cent price rise would recover the cost increase. A loyalty card fixes neither problem.

### Run 2. Moving crates
**Prompt.** A start-up rents plastic crates to people moving home. It wants to enter a city with 900,000 households. Is it worth doing, and how many crates should it buy?

**Data on request.** 11% of households move each year. A rental is 40 crates for two weeks at $1.50 a crate a week. Delivery and collection cost $46 a move, cleaning $0.20 a crate. Crates cost $14. Each needs a third week for return and cleaning. Fixed cost is $310,000 a year. In a survey, 30% said they were "interested". In a similar city, rental reached 8% of moves after three years. 40% of moves happen in the 13 summer weeks.

**Tool output.**
> "99,000 moves × 30% × $120 = $3.6M a year. This is in line with industry reports, which show 34% of urban movers already rent. On average each crate makes 17 trips a year, so buy enough for average demand."

**The mistakes.** Interest is not purchase. The 34% has no source. Average demand is not summer demand.

```calc
Moves a year: 900,000 × 11% = 99,000
Rentals at the rate seen elsewhere: 99,000 × 8% = 7,920
Income: 7,920 × 40 × 1.50 × 2 = 950,400
Contribution per rental: 40 × 1.50 × 2 − 46 − 40 × 0.20 = 66
Yearly profit before crates: 7,920 × 66 − 310,000 = 212,720
Crates for average demand: 7,920 × 40 ÷ (52 ÷ 3) = 18,277
Rentals a week in summer: 7,920 × 40% ÷ 13 = 243.7
Crates for summer: 243.7 × 3 × 40 = 29,244
Cost of crates: 29,244 × 14 = 409,416
Years to pay back: 409,416 ÷ 212,720 = 1.9
```

**Good answer.** Yes, as a staged entry. Expect about $0.95M of income in year three, not $3.6M. Buying for summer takes about 29,000 crates and $0.4M, which pays back in roughly two years once demand is there. Buy a third first. That can serve only about 2.7% of summer moves, so count the customers you turn away as well as the rentals you complete. The business needs about 4.7% of moves over a full year to cover its fixed cost, and a third of the crates cannot reach that. Set the demand level and the date at which you will buy the rest or stop.

```calc
Share of moves at break-even: 310,000 ÷ 66 ÷ 99,000 = 4.7%
Share of summer moves a third of the crates can serve: 29,244 ÷ 3 ÷ (40 × 3) × 13 ÷ (99,000 × 40%) = 2.7%
```

### Run 3. Planting videos
**Prompt.** A company sends 120,000 subscribers a monthly box of seeds and tools. An analyst used an AI tool and found that customers who watch the planting videos leave less often. The team wants to spend $85,000 a month pushing the videos. Should it?

**Data on request.** 30% watch. Watchers leave at 5% a month, others at 9%. A customer contributes $22 a month. If asked for a test: last quarter, half of 40,000 new customers got reminders. Watching rose from 30% to 48%. Monthly leaving was 7.6% with reminders and 7.8% without.

**Tool output.**
> "Videos cut leaving from 9% to 5%. If all 84,000 non-watchers watched, you would keep 3,360 more customers a month, each worth $282. That is $948,000 a month for a cost of $85,000. The data proves the case. Launch now."

**The mistakes.** Every multiplication is correct. First, keen gardeners both watch videos and stay, so much of the gap may be who they are, not what the video does. Second, "all 84,000" is not on offer: strong reminders moved watching by 18 points.

```calc
Leaving rate overall: 30% × 5% + 70% × 9% = 7.8%
Customers kept if the test result holds: 120,000 × (7.8% − 7.6%) = 240
Value of a kept customer: 22 ÷ 7.6% = 289
Monthly value: 240 × 289 = 69,360
Result after cost: 69,360 − 85,000 = −15,640
Fall in leaving needed to pay for the push: 85,000 ÷ 289 ÷ 120,000 = 0.25%
Typical chance variation in the test: (2 × 7.7% × 92.3% ÷ 20,000)^(1 ÷ 2) = 0.27%
```

**Good answer.** Not on this evidence. The only fair comparison is the test. It suggests $69,000 of value for $85,000 of cost. The push needs a fall of about 0.25 points to pay for itself. The test found 0.2, which is smaller than chance alone would often produce, so it cannot settle the question. Keep the videos, hold the push, and ask customers who left what went wrong. Spend more only after a larger test.

**What to learn.** Run 1 is a wrong average, run 2 is a wrong input, run 3 is a wrong idea. Checking arithmetic would have caught none of them.
