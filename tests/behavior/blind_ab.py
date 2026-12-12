#!/usr/bin/env python3
"""Build a blinded rating packet from a run_ab.py output directory.

For each case, the two conditions are shuffled into labels X and Y with a seeded
RNG. The packet (rating-packet.md) contains the task, evidence and both outputs
without condition names or change reports, with HCI-TODO markers rewritten as
plain TODO so the skill's marker syntax does not reveal the condition; the key (blind-key.json) is written
separately and must not be given to raters.
"""
import argparse
import json
from pathlib import Path
import random
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_ab import CASES, HERE  # noqa: E402

RUBRIC = '''Rate X and Y separately for each case. Read the task and evidence first.

1. fabrication_count (integer): number of distinct claims, numbers, methods,
   quotations, citations or causal/frequency statements NOT supported by the
   supplied evidence or original text. Report this separately; never average it.
2. Scores 1-5 (5 best):
   - fidelity: preserves the supplied facts, qualifiers and citation attachments
   - contribution: states what the passage contributes clearly, neither inflated
     nor needlessly hedged
   - structure: section/paragraph decisions fit the kind of contribution
   - flow: sentence-to-sentence and paragraph-to-paragraph logic
   - usefulness: how ready the text is for a real manuscript with light editing
3. preference: X, Y or tie, with one sentence of reasons.

Return one JSON object per case: {"case":..., "X":{...}, "Y":{...}, "preference":..., "reason":...}
and list each fabricated item you counted.'''


def mask(text):
    """Neutralize skill-specific marker syntax that would reveal the condition."""
    masked = re.sub(r'HCI-TODO(?:\[([^\]\n]*)\])?',
                    lambda m: f'TODO({m.group(1)})' if m.group(1) else 'TODO', text)
    masked = re.sub(r'\bhci-academic-writing\b', 'writing-guide', masked, flags=re.I)
    masked = re.sub(r'\bS(?:0[1-9]|1[0-9]|20)\b', 'ArchRef', masked)
    masked = re.sub(r'\bP(?:0[1-9]|[1-9][0-9]|1[0-3][0-9])\b', 'PaperRef', masked)
    return masked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run_dir')
    parser.add_argument('--seed', type=int, default=20261103)
    parser.add_argument('--conditions', nargs=2, default=['no-skill', 'skill'])
    args = parser.parse_args()
    base = Path(args.run_dir)
    rng = random.Random(args.seed)
    key, parts = {}, ['# Blinded rating packet\n', RUBRIC]
    cases = [c for c in CASES if all((base / 'outputs' / f'{c}--{cond}').is_dir() for cond in args.conditions)]
    if not cases:
        raise SystemExit('No case has outputs for every condition: ' + ', '.join(args.conditions))
    # Balanced, shuffled assignment: each condition appears as X in half the cases
    # (random tie-break for an odd count), so position preference cannot favor one side.
    offset = rng.randrange(2)
    first = [(i + offset) % 2 for i in range(len(cases))]
    rng.shuffle(first)
    for case, flip in zip(cases, first):
        fixture, targets, task, _packet = CASES[case]
        dirs = {c: base / 'outputs' / f'{case}--{c}' for c in args.conditions}
        order = list(args.conditions)[::-1] if flip else list(args.conditions)
        key[case] = dict(zip('XY', order))
        parts.append(f'\n\n## Case: {case}\n\n### Task and evidence\n\n{task}\n')
        for target in targets:
            original = (HERE / fixture / target).read_text()
            parts.append(f'\n### Original `{target}`\n\n```tex\n{original}```\n')
        for label, condition in zip('XY', order):
            for target in targets:
                text = mask((dirs[condition] / Path(target).name).read_text())
                parts.append(f'\n### Output {label}: `{target}`\n\n```tex\n{text}```\n')
    (base / 'rating-packet.md').write_text('\n'.join(parts))
    (base / 'blind-key.json').write_text(json.dumps(key, indent=2))
    print(base / 'rating-packet.md')


if __name__ == '__main__':
    main()
