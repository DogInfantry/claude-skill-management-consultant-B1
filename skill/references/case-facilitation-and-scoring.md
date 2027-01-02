# Case Facilitation & Scoring — Run a Case, Grade It, Coach It

How to **run** a case as the interviewer, **score** it on a consistent rubric, and **coach** the gap — plus a deliberate-practice loop and case-log template for getting better over repetitions. This is the operational layer that turns the case banks (`case-bank-interview-classics.md`, `case-bank-worked.md`, `practice-cases-quantified.md`) into live, gradeable practice. Pair it with `case-practice-index.md` to choose what to run next (every case and drill by sector, type and difficulty) and with `case-type-cheat-sheets.md` for the card the candidate should have been holding.

Use it when: acting as an interviewer/coach, scoring a candidate (or yourself), running a mock, or building a structured practice plan. When the user asks Claude to "run me through a case" or "score my structure," this is the operating manual.

---

## Contents
- [Formats: know which case you're running](#formats-know-which-case-youre-running)
- [How to run a case, end to end](#how-to-run-a-case-end-to-end)
- [The scoring rubric (five dimensions, 1–4 each)](#the-scoring-rubric-five-dimensions-14-each)
- [Common mistakes catalogue (what to watch for and coach)](#common-mistakes-catalogue-what-to-watch-for-and-coach)
- [The deliberate-practice loop](#the-deliberate-practice-loop)
- [Case log template (track every rep)](#case-log-template-track-every-rep)
- [Case debrief card](#case-debrief-card)

## Formats: know which case you're running

| Format | Who drives | You (interviewer) do | Best for testing |
|---|---|---|---|
| **Candidate-led** (BCG/Bain-style) | The candidate | Give a lean prompt, answer only what's asked, release exhibits on request | Initiative, prioritisation, ownership |
| **Interviewer-led** (McKinsey-style) | You | Walk them through pre-set questions in sequence, feed data at each | Depth on each step, follow-direction, quant |
| **Collaborative / conversational** | Shared | Treat it as a working session; nudge when stuck | Rapport, real-work feel |
| **Written / group (GD)** | Varies | Give a pack or a group prompt; observe structuring and synthesis | Prioritisation under time; teaming |

**Golden rule of facilitation:** give the candidate only the **prompt** first. Release each data point **when they ask for the right node** — never volunteer the answer. If they ask a vague question ("tell me about costs"), make them sharpen it. The information you *make them earn* is the information you can grade.

---

## How to run a case, end to end

1. **Set the prompt.** Three to five sentences: who the client is and how big, what has happened, the goal with a number and a date, the question. Hold back causes, breakdowns and anything that points to the answer. See [A good opening](#a-good-opening).
2. **Let them clarify.** Reward 2–4 sharp questions (objective, business model, scope, success metric). Penalise diving in with no clarification — or ten scattershot ones.
3. **Take the structure.** Give ~90 seconds of silence. Then have them **walk you through it out loud**. Grade MECE, tailoring, prioritisation, and whether they lead with a hypothesis (see rubric).
4. **Drive the branches.** Follow their lead (candidate-led) or your sequence (interviewer-led). When they ask for data on the right node, hand it over. Keep a light "are we still answering the question?" pressure.
5. **Insert the exhibit.** Hand over one chart at the natural moment. Grade: do they read title/axes, state the insight, quantify the gap, and tie it to the question? (Protocol in `case-cracking-drills.md` Part B.)
6. **Force the math.** Make them set up the approach before computing, and **demand the "so what"** after every number. A correct number with no interpretation is a partial miss.
7. **Ask for the recommendation.** Give a "the CEO just walked in — what do you recommend?" prompt. Expect: **answer first**, 2–3 supporting reasons, risks, and a next step. Top-down, under 60–90 seconds.
8. **Pressure-test.** One or two challenges ("why not the opposite?", "what would change your mind?"). Grade composure and whether they defend with logic vs. crumble or dig in blindly.

### A good opening

| Too thin | Gives it away | Right |
|---|---|---|
| "A ski school wants to grow. How?" | "A ski school turns beginners away on Saturdays because it is short of instructors. How can it grow?" | "Our client is a ski school with 80 instructors and sales of €4M. Sales have been flat for three winters while the resort has got busier. The owners want €5.5M within two winters. How should they get there?" |

A candidate cannot prioritise without knowing the size of the client, the goal and the deadline. They should have to ask for everything else.

### Push back

Agreeing with everything teaches nothing. Do not say "great start" or "good question". React to what was said, in one or two sentences, and hand it back.

| The candidate | You say |
|---|---|
| Lists generic buckets | "That would fit any company. What about this one makes you start there?" |
| Gives equal weight to everything | "You have time for one of those. Which, and why?" |
| Recommends before diagnosing | "What have you seen so far that tells you this is the problem?" |
| States a number and stops | "So what does that mean for the owner?" |
| Is right | "Suppose I disagree. Convince me." |

Press once or twice on a point, then move on. The aim is a reason, not discomfort.

---

## The scoring rubric (five dimensions, 1–4 each)

**Before you score, settle three things:**
1. **Did the opening fit the question asked?** A branch that cannot explain it is a fault in the structure, even if it was dropped later. It is not extra breadth.
2. **Which fact pointed to the answer, and did the recommendation use it?** A recommendation that ignores it is the biggest gap, whatever else went well.
3. **What was the best move?** Name it and quote it, so that the score is fair.

Score each dimension 1 (weak) to 4 (strong). Elite candidates aren't perfect everywhere — they're 3–4 on structure, quant, and synthesis with no 1s.

### 1. Structure & framework
- ☐ MECE — no overlapping buckets, no gaps
- ☐ **Tailored** to this case ("revenue from oil-barrel sales" > "revenue"), not a bolted-on template
- ☐ Used the structure to *drive* the case, not abandoned after minute two
- ☐ Prioritised branches and stated a Day-1 hypothesis

### 2. Analytical & problem-solving (quant)
- ☐ Quick and accurate calculation; approach stated before computing
- ☐ Organised the fact base; kept a complex case structured
- ☐ **Read exhibits accurately** and drew the insight fast
- ☐ Creative in generating causes/options, not just mechanical

### 3. Synthesis & conclusion
- ☐ Conclusions stated **logically and succinctly**, answer-first
- ☐ Backed by evidence developed *during* the case
- ☐ Comprehensive — captured the relevant points, answered the actual question
- ☐ "So what" present on each number and chart

### 4. Communication
- ☐ Verbalised thinking at every stage; no long silent gaps
- ☐ Crisp and concise — no rambling or wandering
- ☐ Built rapport — a conversation, not a monologue
- ☐ Signposted ("three things: first… second… third…")

### 5. Presence & drive
- ☐ **Drove** the case — active, not passive
- ☐ Confident and composed, including under challenge and after a mistake
- ☐ Engaged and enthusiastic
- ☐ Recovered from errors with poise

**Rolling it up (interview-classic style):** an overall read plus two sub-scores that best predict performance — **Quant** and **Creativity/Structure**. A quick 1–3 tag on each (1 = strong, 3 = needs work) is enough to compare cases and track a candidate over sessions.

---

## Common mistakes catalogue (what to watch for and coach)

**Structuring**
- Slapping on a memorised framework regardless of fit ("Porter's for a profitability case").
- Overlapping or non-exhaustive buckets; no prioritisation; no hypothesis.
- Reading the structure silently off the page instead of presenting it.

**During the case**
- Not driving — waiting to be led when the format is candidate-led.
- Diving into computation without stating the approach.
- Getting lost in one branch and forgetting the overall question.
- Asking vague data questions ("what about the market?") instead of targeted ones.

**Exhibits & math**
- Describing a chart instead of extracting its insight; missing the outlier.
- Misreading axes / truncated scales; no quantification ("much bigger").
- A number with no "so what"; not sanity-checking an implausible result.

**Synthesis & communication**
- Presenting analysis instead of an answer; burying the recommendation.
- Rambling; no signposting; monologuing without engaging the interviewer.
- Crumbling under a challenge — or the opposite, defending a wrong point stubbornly.

**Fit** (see `fit-pei-drill-bank.md`)
- "We" instead of "I"; no quantified result; humble-brag "failures"; brochure "why firm" answers.

---

## The deliberate-practice loop

Volume alone doesn't build skill — **targeted repetition on your weakest dimension** does. Budget ~60–80 hours of prep for a full recruiting cycle; most of it should be live cases with feedback, not passive reading.

```
1. CASE   run one case (as candidate or interviewer)
2. SCORE  1–4 on all five dimensions, immediately, honestly
3. DIAGNOSE  find the single lowest dimension
4. DRILL  isolate it — e.g. if quant is the gap, do 10 math drills;
          if structure, do structuring drills; if exhibits, chart drills
5. RE-RUN a fresh case and re-score the same dimension
   → repeat; rotate case types so breadth grows alongside depth
```

Use `case-cracking-drills.md` for the isolated math/exhibit/structuring reps and `case-bank-interview-classics.md` / `case-bank-worked.md` for the full cases. Rotate types (profitability, entry, M&A, growth, pricing, sizing, non-traditional) so no archetype is unfamiliar on interview day.

---

## Case log template (track every rep)

Keep a running log — it turns scattered practice into a visible skill curve and reveals which case *types* and *dimensions* lag.

| Date | Case (name / type / industry) | Format | Partner | Structure | Quant | Synthesis | Comm | Presence | Weakest → drill next |
|---|---|---|---|---|---|---|---|---|---|
| — | Knight Perfumes / profitability / CPG | interviewer-led | — | 3 | 2 | 3 | 3 | 3 | Quant → 10 margin-bridge drills |
| — | Army Hotel / market entry / hospitality | candidate-led | — | 3 | 3 | 2 | 3 | 3 | Synthesis → answer-first reps |

**Review cadence:** every 5–8 cases, scan the log for the lowest recurring dimension and the least-practised case type, and aim the next block there. The goal isn't a perfect score every time — it's no 1s, rising quant/structure/synthesis, and full type coverage before the real thing.

---

## Case debrief card

The log row scores a case; the debrief card captures *what the case taught*. Fill one page within ten minutes of finishing, while the tree and the numbers are still fresh. Re-reading ten cards before an interview day revises more than re-reading ten full cases, because each card holds the structure, the number that cracked the case and the lesson.

```
CASE DEBRIEF CARD
Problem area   type + one-line question (e.g. profitability: "why is margin falling?")
Timeline       since when; sudden or gradual; the deadline for the fix
Case facts     the 3–5 facts that mattered (with numbers), not everything you were told
Approach tree  the L1/L2 structure you used; mark the branch where the answer sat
Conclusion     answer first, in one sentence, with the quantified driver
Recs: short    actions for the next 0–6 months, each with a sized impact
Recs: long     structural moves for 1–3 years
What went well one or two behaviours to repeat (tie them to rubric dimensions)
Could be better one or two specific fixes, each turned into a drill for the next rep
```

**Filled example** [ILLUSTRATIVE]

| Field | Entry |
|---|---|
| **Problem area** | Profitability: a mid-sized packaged-snacks maker's EBITDA margin fell from 14% to 9% over two years on revenue of about Rs 800 crore. |
| **Timeline** | Gradual over two years. The board wants a plan in one quarter. |
| **Case facts** | Company-specific: peers held margin. Volume flat. Modern-trade share of sales doubled, carrying deeper promotional discounts. Edible-oil input costs up about 20%, not passed through. |
| **Approach tree** | Profit → revenue (price, volume, mix) vs cost (fixed, variable, one-off). The answer sat in *price → internal → discount policy* and *variable cost → raw material*. |
| **Conclusion** | Margin fell 5pp: **3pp** from modern-trade discounting and **2pp** from unrecovered input costs (3 + 2 = 5). |
| **Recs: short** | Cap modern-trade promotional depth and move to a scheme that pays on sell-out. Winning back 2pp of the 3pp is worth about Rs 16 crore a year (2% × 800). |
| **Recs: long** | Index-linked supply contracts for the key input; a price-pack architecture that passes cost through by adjusting pack size. |
| **What went well** | Asked "industry-wide or just us?" first, which removed the external branch early (structure). Stated the answer before the supporting detail (synthesis). |
| **Could be better** | Took four minutes on the margin bridge (quant): drill ten margin bridges. Missed the one-off check until prompted: add "normalise one-offs" to the opening checklist. |

**Coaching use:** the "Could be better" row feeds step 4 of the deliberate-practice loop, and the "Approach tree" row is the one to rebuild from memory before the next case of the same type. `references/case-type-cheat-sheets.md` has the starting structures per case type.
