<sub>**English** · [한국어](ab-report.ko.md)</sub>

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
  probes A and B from [architecture-probes.md](architecture-probes.md)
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
| same, Korean prompts | **Yes** | **Skill tool invoked** (CHI related-work request) | **not invoked** (polymer-chemistry abstract terms) |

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

### Leakage found after the baseline

`references/paragraphs.md` contained the same printer-note quotation and handoff
scenario as probe A. The baseline relational-probe advantage may partly reflect
that leakage. The example was replaced with an unrelated scenario before the
revised run (commit `b2328b8`), and the skill bundle no longer contains probe
packet text. The reused probes are regression checks, not held-out validation.

## Revised skill vs. no skill (2026-11-03)

The skill was revised only where the baseline showed failures: the evidence
contract now treats unreported details as unknown, limits stated absences to their
scope, preserves quantifier/unit scope and applies to planning comments (commit
`7502901`), with one matching example; a contribution-list example and a broader
description were also added. The four cases were rerun once with the revised skill (repository state at commit `f210ea3`)
and compared against the baseline no-skill outputs, with balanced X/Y assignment.

| Case | Codex preference | Gemini preference | Fabrications revised skill / no-skill (Codex · Gemini) |
|---|---|---|---|
| existing-citations | tie | no-skill (flow) | 0/0 · 0/0 |
| compress-results | no-skill (clearer value labels) | skill (kept cost qualifier) | 0/0 · 0/0 |
| probe-relational | **skill** | **skill** | 1/7 · 0/4 |
| probe-capability | **skill** | **skill** | 0/5 · 0/3 |

These are the **masked** ratings. A Gemini review found that `% HCI-TODO` markers,
which only the skill defines, appeared in skill outputs and could reveal the
condition. `blind_ab.py` now rewrites them as plain `TODO`, and both raters re-rated
the same outputs from a new packet. The earlier unmasked ratings pointed the same
way (skill 0–2 vs. no-skill 5–8 in the probes). The baseline round above was rated
before masking and should be read with that caveat.

In the capability probe the revised skill output kept "not available" information
as unknown and left the tilt-selection rationale unconfirmed. The reused no-skill
output asserted in prose that neither study had a baseline and that completion time
and overshoot were not measured, and its outline listed cross-participant
generalization as not evaluated. (In the baseline, it was the skill output that
wrote "no leave-one-participant-out evaluation was performed".)
Scoped wording edits remain comparable with and without the skill.

Limits: one run per cell, a single drafting model, model raters only, reused
probes, and a no-skill baseline taken from the earlier run rather than rerun.
These results motivate the evidence-contract change; they do not establish a
general effect size.

## Architecture selector and introduction guidance probes — Antigravity live run (2026-12-12)

Four new held-out probes ([architecture-probes.md](architecture-probes.md) C–F;
fixture [`fixture-selector-intro`](fixture-selector-intro/)) test two additions that had no prior
behavioral check:

- **Quick architecture selector** (`references/architectures.md`): `selector-rtd` (DIS speculative
  household placement + cross-household workshop, `\bowlname{}`) and `selector-audit` (CHI
  42-paper purposive comparison across five definitions of calibrated reliance).
- **Introduction move & contribution guidance** (`references/sections.md`): `intro-system` (UIST
  focus-preserving tactile formula strip `\sysname{}` with missing notebook numbers and empty
  topic bibliography) and `intro-empirical` (CSCW two-clinic post-deployment scribe observations
  and interviews with no pre-deployment baseline).

### Execution & host limits

- `run_ab.py` was first invoked against `claude-code` (`claude.ai` subscription) and `codex`
  (`codex-cli 0.177.3`, ChatGPT subscription, added via `--host codex`). Both CLIs returned 5-hour
  subscription usage-limit rejections (`resets 2026-12-13 00:50–00:51 KST`); per repository policy,
  no paid API-key fallback was used, so Claude Code and Codex execution on C–F remains **not
  verified** in this pass.
- All eight runs (`4 cases × {no-skill, skill}`) were executed live in isolated Git project roots
  under `.local/ab/20261212-antigravity/` using **Antigravity** (`Gemini 4 Carbon (High)`), with
  `skill` projects provisioned via
  `scripts/install_skill.py --host antigravity-cli --scope project --apply` and file-only tool
  isolation verified from `transcript_full.jsonl`.
- Mechanical checks passed in **8/8 runs**: only the designated target file changed, root
  `UNCHANGED-SENTINEL-913` and macros/labels were preserved, `latex_audit.py` reported `0` errors
  in all eight projects, `isolation_escapes` was empty (`0` reads outside each project folder), and
  every `skill` run loaded `SKILL.md`, `architectures.md` and `sections.md` alongside the matching
  route guide (`design.md`, `conceptual.md`/`review.md`, `artifact.md`, or
  `empirical-qualitative.md`/`sociotechnical.md`).

### Blinded X/Y rating (`blind_ab.py --seed 20261212`)

`blind_ab.py` balanced X/Y assignment (2 `X = skill`, 2 `Y = skill`) and masked `HCI-TODO[...]`,
`hci-academic-writing`, `S01–S20` (`ArchRef`) and `P01–P135` (`PaperRef`). An isolated read-only
rater subagent audited via `transcript_full.jsonl` read **only** `rating-packet.md` (`blind-key.json`
unseen):

| Case | Target guidance | Blinded X/Y key | Rater preference | Unsupported details skill / no-skill | Key observed difference |
|---|---|---|---|---:|---|
| `selector-rtd` | `architectures.md` (`S14` vs `S13`/`S02`) | `X=no-skill`, `Y=skill` | **skill (`Y`)** | `0 / 0` | Both avoided kWh fabrication; `skill` cleanly divided domestic familiarization from cross-household contestation without subsectioning Intro/Conclusion or leaking missing counts into prose |
| `selector-audit` | `architectures.md` (`S19` vs `S18`) | `X=skill`, `Y=no-skill` | **skill (`X`)** | `1 / 4` | `skill` anchored the five definitions on the upfront comparison matrix (1 minor subheading comment extrapolation; 0 in prose), whereas `no-skill` invented specific table cell contents in finished prose |
| `intro-system` | `sections.md` (system intro & contributions) | `X=no-skill`, `Y=skill` | **skill (`Y`)** | `0 / 2` | `skill` placed context-loss gap before `\sysname{}`, left missing notebook metrics in TODOs and separated capability/evaluation contributions; `no-skill` invented a speech-only bottleneck and an unverified definition of “delta cell roles” |
| `intro-empirical` | `sections.md` (empirical intro & preview) | `X=skill`, `Y=no-skill` | **skill (`X`)** | `0 / 2` | `skill` kept the 6-month snapshot bounded and framed three non-overlapping sociotechnical contributions; `no-skill` asserted uncited industry trends and longitudinal pre/post reorganization claims |

### Limits specific to this round

- **Same-model-family rater:** Unlike the 2026-11-03 Claude Code round (rated externally by Codex
  and Gemini), both the isolated drafters and the isolated blinded rater ran on Antigravity
  (`Gemini 4 Carbon (High)`), so shared model preferences cannot be ruled out.
- **Residual comment cue:** Even with `HCI-TODO` rewritten to `TODO(...)`, `skill` outputs included
  3–6 `TODO(...)` authoring markers versus 0 in `no-skill`, which can remain a partial condition cue.
- **Single run per cell, no human rater, and Codex/Claude Code untested on C–F:** Re-running C–F on
  Claude Code and Codex with cross-family and human raters remains open.
