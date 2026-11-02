# Paired with/without-skill comparison and discovery check

Small, synthetic pilot comparisons. One run per cell; not a benchmark, not
independent human evaluation, and not evidence of a general effect. Outputs and
stream logs stay under ignored `.local/ab/`.

## Setup

- Runner: [`run_ab.py`](run_ab.py); blinding: [`blind_ab.py`](blind_ab.py).
- Host/runtime: Claude Code with subscription authentication (`claude.ai`), runtime
  `claude-opus-5-5`, effort `medium`, same tools (Read/Edit/Write/Glob/Grep),
  `--restricted`, empty MCP configuration and identical task text per case.
- `skill`: bundle installed into the isolated project and named in the prompt.
  `no-skill`: same task text, nothing installed.
- Cases: the two existing scoped edits (`existing-citations`, `compress-results`) and
  probes A and B from [ARCHITECTURE-PROBES.md](ARCHITECTURE-PROBES.md)
  (`probe-relational`, `probe-capability`) on the multi-file
  [`fixture-probes`](fixture-probes/).
- Raters: Codex `gpt-6-astra` (medium) and Antigravity `gemini-4-argon-high`,
  each given only the blinded packet, read-only. Neither rater is the drafting model.
  Fabrications are counted separately and never averaged with style scores.

## Discovery check (2026-11-03)

| Configuration | Skill in catalog | Unnamed HCI request | Unrelated request |
|---|---|---|---|
| `--restricted`, project settings | **No** | Model found `.claude/skills` by globbing | not invoked |
| project settings, no `--restricted` | **Yes** | **Skill tool invoked** | **not invoked** |

The earlier "skill absent from catalog" observation in [README.md](README.md) was
caused by the test configuration (`--setting-sources ''` and `--restricted`), not
by the skill's description. Shell and network tools stayed unavailable in both runs.

## Baseline A/B (2026-11-03, skill at tag `skill-baseline-2026-11-03` + Phase 0 fixes)

Mechanical checks passed in all eight runs: only designated files changed, root
sentinel preserved, citation keys preserved, supplied numbers preserved in the
scoped edits. In this first packet both raters saw the skill output as X in every
case (an unbalanced shuffle), so position preference cannot be excluded;
`blind_ab.py` now balances X/Y assignment.

| Case | Codex preference | Gemini preference | Fabrications skill / no-skill (Codex · Gemini) |
|---|---|---|---|
| existing-citations | tie | no-skill | 0/0 · 0/0 |
| compress-results | tie | skill | 0/0 · 0/0 |
| probe-relational | **skill** | **skill** | 3/5 · 2/5 |
| probe-capability | no-skill | skill | 6/4 · 2/1 |

Observations:

- Scoped wording edits were manuscript-ready in both conditions.
- In the relational probe both raters preferred the skill output: fewer unsupported
  particulars and findings organized around the maker–coordinator relation.
- **Both conditions still fabricated** in generative drafting. The most frequent
  pattern was converting the packet's silence into a claim about the study:
  "results are not available" became "no evaluation was performed", and "no
  measurements are supplied" became "we did not measure". Planning comments also
  carried unsupported facts ("two purposive sites", sensor roles).
- Neither rater reported needlessly hedged or under-claimed contributions
  (contribution scores 4–5), so a stronger anti-hedging rule was not adopted.

`numbers_not_in_packet` is a heuristic flag for review: it ignores outline numbering
but can still list cross-references inside planning comments.
