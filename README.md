# Management Consultant Skill for Claude and Other AI Agents

The Management Consultant Skill turns an AI assistant into a consulting partner and case-interview coach. It structures business problems, works out the numbers, writes the memo, and runs mock case interviews that score you on what you actually said. It works in Claude, Codex, Gemini CLI, GitHub Copilot, Cursor and Ollama.

[![Check the library](https://github.com/DogInfantry/claude-skill-management-consultant-B1/actions/workflows/check-skill-integrity.yml/badge.svg)](https://github.com/DogInfantry/claude-skill-management-consultant-B1/actions/workflows/check-skill-integrity.yml)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](./LICENSE)
[![Release](https://img.shields.io/github/v/release/DogInfantry/claude-skill-management-consultant-B1)](https://github.com/DogInfantry/claude-skill-management-consultant-B1/releases)

**142 reference files · 114 practice cases · 29 estimates · every practice calculation recomputed by script · free**

## Install in Claude, Codex, Gemini or Copilot

**Claude Code**

```
/plugin install management-consultant --marketplace DogInfantry/claude-skill-management-consultant-B1
```

On an older version, run `/plugin marketplace add DogInfantry/claude-skill-management-consultant-B1` and then `/plugin install management-consultant`.

**Claude on the web, desktop or phone:** open [Plugins](https://claude.ai/customize/plugins), choose **Add > Add marketplace**, enter `DogInfantry/claude-skill-management-consultant-B1`, then add the plugin.

**Codex, Gemini, Copilot, Cursor, Ollama and others:** see [INSTALL.md](./INSTALL.md).

## What it does: five modes

You do not need to name a mode. Ask in your own words and the skill picks one.

| Mode | Ask for | What you get |
|---|---|---|
| **Solve** | "Margins at our 40-store chain fell from 9% to 6%. What should we do?" | An answer first, then the structure, numbers, risks and next steps |
| **Interview me** | "Interview me. Medium pricing case." | A prompt, then silence. Data only when you ask for it. Scores at the end, with quotes from your answers |
| **Drill** | "Drill me on case math, one question at a time." | One question, feedback on your slip, then a harder one |
| **Critique** | "Here is my issue tree. What is wrong with it?" | The biggest problem first, your numbers checked, and a better version |
| **Deliver** | "Write a one-page memo to the board on closing two depots." | A memo, deck outline or one-pager for a named reader and decision |

```mermaid
flowchart LR
    Q["Your request"] --> S["SKILL.md<br/>picks the mode"]
    S --> R["Opens only the<br/>1 to 3 files it needs"]
    R --> A["Answer first,<br/>numbers worked out"]
```

## Example case

From the library, shortened:

> **Prompt.** A vendor says its AI note-taker saves social workers 45% of the time they spend on notes. The agency has 300 workers. Is it worth $310,000 a year?
>
> **Data, if you ask.** Notes take 7 hours a week. Checking the draft takes 1.1 hours. In a trial, 65% kept using it.
>
> **Insight.** The true saving is 42% of the claim, and it is worth paying for only if the hours become home visits.
>
> **Trap.** Counting hours saved as money saved. No salary goes away.

Every case has the same shape: prompt, data held back, structure, numbers, insight, trap. All of them are scenarios written for this library, with figures marked as illustrative.

## What is inside

| Area | Covers |
|---|---|
| **Case and product practice** | Mock cases, short cases, estimates, drills, scoring, fit questions, product and SQL rounds, cases solved with an AI tool |
| **Thinking and numbers** | Issue trees, hypotheses, synthesis, unit economics, statistics, charts |
| **Strategy, pricing and deals** | Growth, competition, pricing, due diligence, integration, restructuring |
| **Operations, organisation and change** | Cost, supply chain, workforce, transformation, risk |
| **AI** | Choosing uses, business case, law, cost per completed task, limits for agents, working with AI on a project |
| **Communication and clients** | Storylines, memos, board papers, stakeholders, negotiation, proposals |
| **Industries** | Twelve global sector guides and 34 India sectors with dated figures |
| **Real companies** | 16 studies of deals and governance failures |

The full list, with one line on each file, is in [`skill/SKILL.md`](./skill/SKILL.md#reference-library).

## Start here

| You are | Begin with |
|---|---|
| **Preparing for case interviews** | "Make me a four-week plan", or the [case index](./skill/references/case-practice-index.md) |
| **Short of time** | [One card per case type](./skill/references/case-type-cheat-sheets.md) and [quick drills](./skill/references/case-cracking-drills.md) |
| **Facing an interview with an AI tool** | [How to work, check and explain](./skill/references/ai-assisted-case-interview.md), with three practice runs |
| **Interviewing for product roles** | [Why a metric dropped](./skill/references/product-rca-casebank.md) and [product sense](./skill/references/product-sense-casebank.md) |
| **Solving a problem at work** | Describe it, with the numbers you have and the date you need an answer |
| **Reading without an AI assistant** | [FRAMEWORKS.md](./FRAMEWORKS.md) and [five longer cases](./CASE-STUDIES.md) |

## Questions

### What is the Management Consultant Skill?

It is a free, open-source set of instructions and reference files that makes an AI assistant work as a management consultant and case-interview coach. It has five modes: solve, interview, drill, critique and deliver.

### How do I practise case interviews with an AI?

Install the skill, start a new chat and type "Interview me. Medium profitability case." The assistant gives a prompt and waits. Ask for data as you would with a real interviewer, then give a recommendation. It scores structure, analysis, conclusion, communication and drive, and names one drill for your biggest gap.

### Which assistants does it work with?

Claude (Claude Code, web, desktop, phone and Cowork), Codex, Gemini CLI, GitHub Copilot, Cursor and Ollama. Any other chat tool, including ChatGPT, can use it if you attach `skill/SKILL.md` and the files you need.

### How is it different from asking an AI to "act like a consultant"?

A prompt sets a tone. The skill adds working rules, cases with answers fixed in advance, scoring rules and dated figures, and it opens the right file when needed.

### Which frameworks and case types does it cover?

Issue trees, MECE, the pyramid principle, Porter's Five Forces, 3C's, Ansoff, value chain, unit economics, NPV and IRR. Case types include profitability, market entry, pricing, growth, M&A, private equity, operations, market sizing and guesstimates, public sector and product. The quick list is in [FRAMEWORKS.md](./FRAMEWORKS.md).

### Does it cover India?

Yes. There are [34 sector guides with dated figures](./skill/references/india-sector-primers.md), plus India cases, estimates and product interviews.

### Do I need a paid plan?

No. A paid plan helps with long sessions. Which model to use is in [INSTALL.md](./INSTALL.md#model-and-effort).

### Can I use it for real work?

Yes, as a thinking aid. Check figures before you rely on them, and keep confidential data out of tools your organisation has not approved. It is not legal, financial or investment advice.

### Is it connected to McKinsey, Bain, BCG or any other firm?

No. It is independent and not endorsed by anyone. Firm names appear only to describe well-known interview formats and methods, or as the subject of analysis.

### How are the numbers checked?

`python scripts/check_repo.py` recomputes the calculations in the practice files, and also checks links, routing and counts. It runs on every pull request. It cannot judge whether an assumption is sensible, so please [report anything that looks wrong](https://github.com/DogInfantry/claude-skill-management-consultant-B1/issues).

## For AI agents

If you are an agent reading this repository, load [`skill/SKILL.md`](./skill/SKILL.md) first. It picks the mode and lists every reference file with one line on when to open it. Open one to three files, not the whole library. Short rules for working in this repository are in [AGENTS.md](./AGENTS.md).

## Contribute and support

Corrections, fresher figures and new cases are welcome. Read [CONTRIBUTING.md](./CONTRIBUTING.md) first. Good places to start are the [open issues](https://github.com/DogInfantry/claude-skill-management-consultant-B1/issues).

If it helped you, [star the repo](https://github.com/DogInfantry/claude-skill-management-consultant-B1), share it, or support it through [GitHub Sponsors](https://github.com/sponsors/DogInfantry) or [Ko-fi](https://ko-fi.com/doginfantry).

## Licence

Apache 2.0. Use, adapt and share it, and keep the [NOTICE](./NOTICE). For citation, see [CITATION.cff](./CITATION.cff). For AI crawlers, see [llms.txt](./llms.txt).
