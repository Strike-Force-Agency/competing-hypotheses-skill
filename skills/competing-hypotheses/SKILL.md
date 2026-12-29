---
name: competing-hypotheses
description: Use when asked "why is X happening", "what went wrong", "should we do X", or before acting on any diagnosis, forecast, or finding. Runs a structured analysis of competing hypotheses - rival explanations, questions that tell them apart, odds, a tripwire - and a stopping rule that says how deep to question before acting, sized to what a wrong call costs.
---

# Competing hypotheses

A method for deciding under uncertainty, adapted from Richards Heuer's *Psychology of Intelligence Analysis* (CIA, 1999). The mind locks onto the first explanation that fits and then collects support for it. This skill forces the opposite order: list the rivals first, look for evidence that kills them, and act only when the stopping rule says the answer is good enough.

## When to use it

- A "why" question: why did sales drop, why is the test flaky, why did the campaign miss.
- A decision with money, time or reputation on it.
- Any time you are about to report a finding or act on a diagnosis.

Skip it for a lookup, a preference, or an action that is free to undo.

## Step 0: size the question

Pick the tier before anything else. The tier sets how many hypotheses, how many questions and what proof you need.

| Tier | The action is | Hypotheses | Questions per hypothesis | Act when |
|---|---|---|---|---|
| 0 | Free to undo, minutes of cost | 1 plus "or it is chance" | Base rate only | Immediately; note what would show you were wrong |
| 1 | Undoable, costs hours or tens of dollars | 3 | 1 opener + 1 follow-up | Leader at 50% and 15 points ahead |
| 2 | Costly or slow to undo | 4 or more | 1 opener + 4 follow-ups | Leader at 60% and 20 points ahead, linchpin checked |
| 3 | Cannot be undone, or legal, safety, public, large money | 4 or more | 1 opener + 4 follow-ups | Tier 2 bar, plus an independent critic, plus the owner's yes |

If you cannot tell the tier, go one tier up.

## Step 1: check the finding before explaining it

Most wasted analysis explains something that is not true. Before any hypothesis:

1. Where did the number come from? Read it from the system that owns the fact, not from a proxy or a label.
2. What is the base rate? How often does this happen normally, for things like this?
3. Could the measurement itself be the cause (a filter, a stale cache, a changed definition)?

"The data is wrong" is always hypothesis number one until ruled out.

## Step 2: list rival hypotheses

Write every explanation a reasonable person might hold, including the dull ones: chance, measurement error, nothing changed. Make them distinct: two hypotheses that would produce the same evidence are one hypothesis.

## Step 3: write questions that separate them

For each hypothesis, one opener and then follow-ups on the answer. A good question is diagnostic: the rivals predict different answers. A question every hypothesis answers the same way is worthless, however interesting. Drop it.

Each answer is `yes`, `no` or `not read`. Never guess an answer. `not read` is data: it marks a blind spot.

## Step 4: score by disproof

Fill the grid: for each answer, mark each hypothesis consistent (+), inconsistent (-) or strongly inconsistent (--). Rank hypotheses by how little evidence contradicts them, not by how much supports them. Supporting evidence is cheap; almost anything is consistent with several stories.

`scripts/ach.py` does the arithmetic from a JSON grid and prints the ranking, the linchpins and the blind spots.

## Step 5: find the linchpin

Which one or two answers carry the conclusion? If that answer were wrong, would the leader change? If yes, verify that answer directly before acting. It is the cheapest insurance in the method.

## Step 6: apply the stopping rule

Stop questioning and act when any of these is true:

1. **Bar met.** The leader clears the tier's bar from Step 0.
2. **No question left that could change the action.** For each remaining question, ask: is there any answer to this that would make me do something different? If no, it is curiosity, not analysis.
3. **Flat.** Two questions in a row moved the leader by under 5 points.
4. **Round limit.** Tier 1: two rounds. Tier 2 and 3: three rounds.

If you hit rule 3 or 4 without meeting the bar, do not keep digging and do not pick a winner. Run the smallest undoable test that splits the top two hypotheses, and let the result decide.

Never stop because the first explanation felt right, or because the evidence so far agrees with what you expected.

## Step 7: state the call

Report in this shape:

- **Call:** the leading hypothesis and its odds as a number, with the runner-up and its odds.
- **Why:** the two or three answers that did the work.
- **Linchpin:** the assumption that would flip it, and whether it was checked.
- **Blind spots:** what was `not read`, and whether it could change the call.
- **Action:** what you are doing now.
- **Tripwire:** the specific observation, by a specific date, that means the call was wrong.

## Step 8: grade it later

Write the odds down. When the outcome is known, score them. A method you never grade is a ritual. If your 70% calls come true half the time, lower your confidence across the board.

## Common mistakes

- **Explaining a number nobody verified.** Step 1 exists because this is the most expensive mistake.
- **Counting support.** Ten consistent facts lose to one that cannot be true under the hypothesis.
- **One hypothesis wearing three names.** If no evidence could separate them, merge them.
- **Treating absence as nothing.** What should you be seeing if this were true, and are you?
- **Questioning forever.** Past the stopping rule, more analysis is a way of not deciding.
- **Words instead of odds.** "Likely" means 55% to one reader and 90% to another. Give the number.

## Worked example

`examples/slow-sales.json` is a small grid. Run:

```bash
python3 scripts/ach.py examples/slow-sales.json   # run from the skill folder
```
