# Working with AI on a Project

How a consultant divides work between people, models and agents, checks the result, protects the client and prices the work. For AI strategy, use `genai-enterprise-strategy.md`. For design and cost of an AI product, use `ai-product-and-agent-economics.md`.

Facts about models were checked in December 2026. Worked figures are `[ILLUSTRATIVE]` and machine-checked.

## Contents
- [Your job when AI does the first draft](#your-job-when-ai-does-the-first-draft)
- [Dividing the work](#dividing-the-work)
- [Briefing an AI](#briefing-an-ai)
- [Ways to combine agents](#ways-to-combine-agents)
- [Checking AI work](#checking-ai-work)
- [What to know about models](#what-to-know-about-models)
- [Getting the data ready](#getting-the-data-ready)
- [Protecting the client](#protecting-the-client)
- [Team and roles](#team-and-roles)
- [Selling and pricing](#selling-and-pricing)
- [Staying independent of vendors](#staying-independent-of-vendors)
- [Is the client ready?](#is-the-client-ready)

## Your job when AI does the first draft

Drafting becomes cheap. Four things do not:

1. **Asking the right question.** A model answers the one it is given.
2. **Knowing what is missing.** It cannot see the politics, the failed attempt in 2019 or the number nobody trusts.
3. **Checking.** You sign the page, so you are responsible for every figure on it.
4. **Getting people to act.** That still happens in rooms.

Use the time saved to talk to more customers, test the answer harder or finish sooner. Do not use it to make a longer deck.

## Dividing the work

| Work | AI | Person |
|---|---|---|
| Framing the problem | Suggests angles you missed | Decides the question with the client |
| Desk research | Finds, reads and summarises | Opens the source for every fact used |
| Interviews | Drafts the guide, transcribes, groups themes | Asks, listens, notices what is avoided |
| Data work | Writes code, cleans, charts | Agrees definitions, checks totals to a known figure |
| Modelling | Builds the first version, tests cases | Chooses assumptions, reviews formulas |
| Storyline and pages | Drafts and shortens | Writes the headline, cuts pages |
| Recommendation | Argues the other side | Decides |
| Client meetings | Prepares likely questions | Everything else |

**A simple test.** Give AI the task if checking takes much less time than doing. If checking means doing the work again, do it yourself.

A task takes 6 hours by hand. Drafting with AI takes half an hour and checking takes 1.5.

```calc
Hours with AI: 0.5 + 1.5 = 2.0
Hours when a third of drafts must be redone: 2.0 + 6 ÷ 3 = 4.0
```

## Briefing an AI

Brief it as you would a capable new colleague who knows nothing about the client.

1. **Purpose.** What decision is this for, and who reads it?
2. **Task.** One result, stated plainly.
3. **Material.** The files and facts to use, and whether it may search for more.
4. **Method and limits.** Definitions, period, currency, what to leave out.
5. **Output.** Format, length and an example if style matters.
6. **Honesty.** Mark assumptions, cite the source for each fact, and say what it could not find.

> "The board decides on Friday whether to close two depots. Using the attached cost file only, calculate the yearly saving for each depot in FY26 rupees. Leave out head-office cost. Give a table with the formula for each line, then list any cost you were unsure how to treat. Do not make a recommendation."

Newer models follow instructions closely. Say what you want once. Piling on "be thorough" and "check twice" mostly adds length and cost.

## Ways to combine agents

| Pattern | How it works | Use when |
|---|---|---|
| **One agent** | Does the whole task | Start here. Usually enough |
| **Chain** | Each step feeds the next, with a check between | Steps are fixed and different |
| **Side by side** | Several take separate parts | Parts do not depend on each other, such as ten competitors |
| **Maker and checker** | One drafts, a fresh one looks for faults | Mistakes are costly and can be described |
| **Lead and helpers** | One plans, hands out work, combines | The job is too large for one to hold |

More agents mean more cost and more joins where facts get lost. Add one only when you can say what it fixes.

**Between steps,** pass structured results with sources, not paragraphs. Keep the raw material, so that any figure can be traced back.

**A checker must be independent.** Give it the source and the draft, not the first agent's reasoning. Ask it for faults, not for an opinion. Then check its findings, because checkers also invent problems.

## Checking AI work

| Level | What | Check |
|---|---|---|
| **Light** | Sorting, formatting, first ideas | Read a sample |
| **Normal** | Summaries, code, charts | Match totals to a known figure. Open the sources you rely on |
| **Full** | Anything a client will see or act on | Every number and name traced to a source by a person |

**Seven quick questions**
1. Does each fact have a source, and does the source say that?
2. Do totals match something already agreed?
3. Is any precise figure there without a source?
4. Are dates, currency and units the same throughout?
5. Is it mixing cause with two things that move together?
6. What would I expect to see that is not here?
7. Does it agree with me too easily?

**Signs of invention:** round percentages credited to "studies", quotations nobody can find, reports with plausible titles, and rows of a table that are too neat.

**Keep a short log** of mistakes found: task, type and how it was caught. After a month it tells you where to check harder and where to relax.

## What to know about models

- **They predict text.** They can reason well and still state something false in the same calm voice.
- **They hold a lot, but not evenly.** Leading models accept about a million tokens at once, very roughly 550,000 English words. Choose the material anyway. A short, relevant pack beats everything you have.
- **They reason for longer if told to.** Many now have an effort setting. Use low for simple tasks and high for difficult ones. It affects cost and time as well as quality. Older advice about lowering "temperature" does not apply to several of the newest models, which no longer accept the setting.
- **Use code for sums.** Ask the tool to calculate with code and show it.
- **Knowledge stops at a date.** For anything recent, supply the document or allow a search.
- **The same request can give different answers.** For work that must be repeatable, save the prompt, the model version and the inputs.
- **Models built for prediction** (demand, churn, fraud) are different from language models. They need past data, a separate test set and regular checks as the world changes. See `ai-ml-analytics.md`.

## Getting the data ready

Three layers, built in this order. You do not need to finish one everywhere before starting the next: do all three for one use.

| Layer | Must be true | Question to ask |
|---|---|---|
| **1. Data** | The right data exists, someone owns it, people agree what it means | "Show me last month's number from two systems. Do they match?" |
| **2. Analysis** | Measures and definitions are agreed and tested | "What decision changes if this moves?" |
| **3. Action** | Output reaches people in the tools they use, with limits and a way back | "What happens in the first hour after it is wrong?" |

Unfinished data is the usual reason for delay. Test it in week one with a real question.

## Protecting the client

**Before any client data goes into a tool**
- Check the contract, the client's own AI policy and your firm's approved list.
- Confirm where the data goes, how long it is kept and that it will not be used for training.
- Remove names and personal details that the task does not need.
- Never use a personal account.
- Tell the client where AI is used in the work. Agree it at the start.

**Risks to look for in a client's systems**

| Risk | Example | Control |
|---|---|---|
| **Hidden instructions** | A supplier's PDF tells the agent to approve it | Treat outside text as data, and approve risky actions by hand |
| **Too much access** | An assistant can read every salary | Its own identity, least access, regular review |
| **Leaks** | Staff paste contracts into a free tool | An approved tool that is easier to use, and clear rules |
| **Exposed keys** | A password saved in shared code | Secret storage, scanning, rotation |
| **Bad source data** | An out-of-date policy still in the library | Owners and expiry dates for documents |
| **No record** | Nobody can say why a claim was refused | Logs of inputs, actions and approvals |

Rules by country: [the law section](genai-enterprise-strategy.md#the-law-december-2026).

## Team and roles

A team can be smaller, but it still needs experienced people at the start, to set the question, and at the end, to check the answer.

| Role | Does |
|---|---|
| **Lead** | Owns the question, the client and the answer |
| **Expert in the subject** | Says what is plausible and what is missing |
| **Analyst** | Runs the AI work, checks it and keeps the evidence trail |
| **Data or AI engineer** | Joins when systems must be connected or a tool will stay |

**Train juniors on purpose.** If they only check, they never learn what good looks like. Have them do the first one by hand, then compare. How firms are changing shape: `pyramid-to-diamond.md`.

## Selling and pricing

If work takes fewer hours, charging by the hour gives the gain away and rewards slowness.

| Model | Works when | Watch |
|---|---|---|
| **Fixed price for a defined result** | Scope is clear | Changes in scope |
| **Subscription or retained team** | The need continues | Agree what is included |
| **Share of the benefit** | The benefit can be measured and you influence it | Baseline, timing, a cap |
| **By the hour** | The scope is truly unknown | Say why, and set a limit |

**Example.** A project used to take 1,200 hours at a cost of $110 an hour and sold for $240,000, or $200 an hour. With AI it takes 750 hours plus $9,000 of tools.

```calc
Old margin: 240,000 − 1,200 × 110 = 108,000
New cost: 750 × 110 + 9,000 = 91,500
Margin if hours are billed at the old $200 rate: 750 × 200 − 91,500 = 58,500
Margin at a fixed price of $210,000: 210,000 − 91,500 = 118,500
```

The client pays 12.5% less and gets it sooner. The firm earns more than before. Billing by the hour would nearly halve the margin.

**Do not promise** "five times faster". Promise a date, a result and how it will be checked.

## Staying independent of vendors

- Recommend from a test on the client's own cases, and say so if you have a commercial tie to a vendor.
- Keep instructions, examples and tests outside the vendor's product, in the client's hands.
- Prefer common ways to connect tools and data over private ones.
- Ask for the exit before signing: export format, notice before a model is withdrawn, price changes.
- Accept some lock-in when it buys speed. Just write down what leaving would cost.

## Is the client ready?

Score each from 1 to 5.

| Area | 1 | 5 |
|---|---|---|
| **Purpose** | "We need AI" | A named problem with a cost |
| **Data** | Scattered, disputed | Owned, trusted, reachable |
| **People** | Nobody has the time | Business owner and builder named |
| **Control** | No rules, or a ban | Clear limits and quick approval |
| **Will to change** | A tool added to the old process | Leaders ready to change roles and targets |

- **Any score of 1:** fix that first. The total does not matter.
- **Mostly 2 and 3:** do one narrow use from start to finish, and build the missing parts for it.
- **Mostly 4 and 5:** redesign a whole process.
