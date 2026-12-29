#!/usr/bin/env python3
"""ach.py - score a grid of competing hypotheses. Standard library only.

Input: a JSON file
  {"tier": 2,
   "hypotheses": {"PRICE": {"label": "priced too high", "prior": 0.25}, ...},      prior optional (equal when missing)
   "questions": [{"id": "P1", "text": "...", "answer": "yes" | "no" | null,
                  "marks": {"yes": {"PRICE": 1, "DEMAND": -1}, "no": {"PRICE": -2}}}, ...]}
  marks: +1 consistent, -1 inconsistent, -2 strongly inconsistent, for the answer that was given. null = not read.

Output: ranking with odds, linchpins (answers whose flip changes the leader), blind spots, and whether the tier's bar is met.
Exit 0 = bar met, 1 = not met (keep going or run a test), 2 = the grid could not be read or too little of it was answered.
"""
import json, math, sys

LAMBDA, MU = 1.0, 0.35            # disproof weighs about 3x support
BARS = {0: (0.0, 0.0), 1: (0.50, 0.15), 2: (0.60, 0.20), 3: (0.60, 0.20)}   # tier -> (leader odds, lead over the runner-up)
MIN_ANSWERED = 0.5


def weigh(hyps, questions):
    w = {}
    for h, spec in hyps.items():
        minus = plus = 0.0
        for q in questions:
            m = (q.get('marks') or {}).get(q.get('answer') or '', {}).get(h, 0)
            if m < 0:
                minus += -m
            elif m > 0:
                plus += m
        w[h] = float((spec or {}).get('prior') or 1.0 / len(hyps)) * math.exp(-LAMBDA * minus + MU * plus)
    tot = sum(w.values()) or 1.0
    return sorted(((h, v / tot) for h, v in w.items()), key=lambda x: -x[1])


def linchpins(hyps, questions, leader):
    out = []
    for i, q in enumerate(questions):
        if q.get('answer') not in ('yes', 'no'):
            continue
        flipped = [dict(x) for x in questions]
        flipped[i]['answer'] = 'no' if q['answer'] == 'yes' else 'yes'
        new = weigh(hyps, flipped)[0][0]
        if new != leader:
            out.append((q.get('id', str(i)), q.get('text', ''), new))
    return out


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        g = json.load(open(argv[1]))
        hyps, questions = g['hypotheses'], g['questions']
        tier = int(g.get('tier', 2))
        if len(hyps) < 2 or not questions or tier not in BARS:
            raise ValueError('need 2+ hypotheses, 1+ questions and a tier 0-3')
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f'NOT READ: {type(e).__name__}: {e}')
        return 2
    answered = [q for q in questions if q.get('answer') in ('yes', 'no')]
    share = len(answered) / len(questions)
    blind = [q for q in questions if q.get('answer') not in ('yes', 'no')]
    rank = weigh(hyps, questions)
    (lead, p), (second, p2) = rank[0], rank[1]
    print(f'Tier {tier}. {len(answered)} of {len(questions)} questions answered ({share:.0%}).\n')
    for h, v in rank:
        print(f'  {v:5.0%}  {h:<10} {(hyps[h] or {}).get("label", "")}')
    pins = linchpins(hyps, questions, lead)
    print('\nLinchpins (verify these before acting):' if pins else '\nNo single answer flips the leader.')
    for qid, text, new in pins:
        print(f'  {qid}: {text}  -> a wrong answer here makes {new} the leader')
    if blind:
        print('\nBlind spots (not read):')
        for q in blind:
            print(f'  {q.get("id", "?")}: {q.get("text", "")}')
    if share < MIN_ANSWERED:
        print(f'\nNOT ENOUGH READ: under {MIN_ANSWERED:.0%} of the questions have an answer. No call.')
        return 2
    need_p, need_gap = BARS[tier]
    ok = p >= need_p and (p - p2) >= need_gap
    print(f'\n{"BAR MET" if ok else "BAR NOT MET"}: {lead} {p:.0%}, {second} {p2:.0%} '
          f'(tier {tier} needs {need_p:.0%} and a {need_gap:.0%} lead).')
    if not ok:
        print(f'Next: ask the question that splits {lead} from {second}, or run the smallest undoable test between them.')
    elif tier == 3:
        print('Tier 3: also needs an independent critic and the owner\'s yes before acting.')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
