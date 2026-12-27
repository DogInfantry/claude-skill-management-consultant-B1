# Contributing

Corrections, fresher figures and new cases are all welcome. Small changes are the easiest to accept.

## What helps most

| Contribution | Example |
|---|---|
| **A correction** | A wrong figure, a weak assumption, an unclear sentence |
| **A fresher number** | A newer market size, law or price, with its date |
| **A new case** | A sector or problem the [case index](./skill/references/case-practice-index.md) does not cover yet |
| **A new reference file** | Cybersecurity, education or semiconductors. See the [open issues](https://github.com/DogInfantry/claude-skill-management-consultant-B1/issues) |

For a new reference file, open an issue first so that nobody does the work twice.

## Rules for everything

1. **Write it yourself.** Do not copy or reword cases or text from books, courses, firms or real interviews.
2. **No confidential material.** No client names, project details or internal documents.
3. **Date your figures.** Say what is measured, where and when. Give the source in the pull request.
4. **Mark invented numbers** `[ILLUSTRATIVE]`.
5. **Use short, plain sentences.** Many readers are not native English speakers.
6. **Leave out what any capable model already knows.** Add judgement, numbers, traps and examples.

## Adding a case

Every case has the same shape. Match the headings used in the file you add to.

| Part | Contains |
|---|---|
| **Prompt** | Two or three sentences: who, what happened, the question |
| **Data** | Facts the interviewer gives only when asked |
| **Structure** | How to break the question down |
| **Numbers** | The calculation, in a `calc` block |
| **Insight or answer** | What the numbers mean and what to do |
| **Trap** | The mistake a good candidate might make |

| Kind of case | File in `skill/references/` |
|---|---|
| Mock interview with held-back data | `case-bank-interview-classics.md` |
| Longer, led by numbers | `practice-cases-quantified.md` |
| Short, one idea | `case-bank-worked.md` |
| People, public services, technology or impact | `case-bank-unconventional.md` |
| India | `india-guesstimates-and-cases.md` |
| Product | `product-rca-casebank.md` or `product-sense-casebank.md` |
| Solved with an AI tool | `ai-assisted-case-interview.md` |

Then add a row to `case-practice-index.md` with the type, sector and level.

## Writing calculations

Put each calculation in a fenced block marked `calc`. The check script recomputes every line.

````
```calc
Contribution per order: 24 × 35% − 5.20 = 3.20
Orders to break even: 48,000 ÷ 3.20 = 15,000
Rough share of the city: 15,000 ÷ 410,000 ≈ 3.7%
```
````

- `=` means the result is correctly rounded. `≈` allows a 3% difference.
- Put a label and a colon first. Units and currency signs are fine.
- Write large numbers in full, or use `k`, `M`, `B`, `L` (lakh) or `cr` (crore) directly after the number.

## Adding a reference file

- Aim for 150 to 300 lines. If it is longer, ask whether it should be two files.
- Open with one or two sentences on when to use it.
- Over 100 lines, add a `## Contents` list with links.
- Prefer tables and worked examples to long paragraphs.
- List it once in the reference library in `skill/SKILL.md`.
- Update the file count wherever the check script asks for it.

## Before you open a pull request

```bash
python scripts/check_repo.py
```

It needs only Python, with nothing to install. It must finish with 0 errors. It checks calculations, links, contents lists, routing, the case index and file counts.

If you changed `skill/SKILL.md`, also try the prompts in [EVALS.md](./EVALS.md).

In the pull request, say what changed, why, and where any new figures came from. Keep each one to a single topic.

## What will be turned down

- Copied or lightly reworded material
- Lists of frameworks with no example or judgement
- Figures with no date or source
- A file that repeats an existing one

## Licence

By contributing, you agree that your work is released under the [Apache 2.0 licence](./LICENSE).
