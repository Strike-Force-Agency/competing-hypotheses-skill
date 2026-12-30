# Competing hypotheses: a Claude skill

A skill that makes Claude reason like an intelligence analyst before it acts: list the rival explanations, ask the questions that tell them apart, score by what is disproved, give odds, and stop questioning when a stopping rule says the answer is good enough.

Adapted from Richards Heuer's *Psychology of Intelligence Analysis* (CIA Center for the Study of Intelligence, 1999).

## What it adds

- **A tier for every question.** How much analysis a call gets depends on what a wrong call costs and whether it can be undone.
- **A stopping rule.** Four conditions that end the questioning, so analysis does not become a way of not deciding.
- **"Check the finding first."** The most expensive mistake is explaining a number nobody verified.
- **A scoring script.** `scripts/ach.py` ranks hypotheses from a JSON grid, names the answers the conclusion hangs on, and lists blind spots. Python standard library only.

## Install

Claude Code, for every project on this machine:

```bash
git clone https://github.com/Strike-Force-Agency/competing-hypotheses-skill.git
```

```bash
mkdir -p ~/.claude/skills && cp -R competing-hypotheses-skill/skills/competing-hypotheses ~/.claude/skills/
```

For one project, copy the same folder into that project's `.claude/skills/` instead.

## Use

Ask a "why" or "should we" question, or type `/competing-hypotheses`. To score a grid by hand:

```bash
python3 ~/.claude/skills/competing-hypotheses/scripts/ach.py ~/.claude/skills/competing-hypotheses/examples/slow-sales.json
```

Exit code 0 means the bar for that tier is met, 1 means keep going or run a test, 2 means the grid could not be read or too little of it was answered.

## The tiers

| Tier | The action is | Act when |
|---|---|---|
| 0 | Free to undo | Immediately, with a note of what would show you were wrong |
| 1 | Undoable, small cost | Leader at 50% and 15 points ahead |
| 2 | Costly or slow to undo | Leader at 60% and 20 points ahead, linchpin checked |
| 3 | Cannot be undone, or legal, safety, public, large money | Tier 2 bar, an independent critic, and the owner's yes |

The cut-offs are starting values. Grade your calls and move them.

## License

MIT. See `LICENSE`.
