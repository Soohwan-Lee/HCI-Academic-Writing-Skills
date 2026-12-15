<sub>**English** · [한국어](prose-style-probes.ko.md)</sub>

# Prose-style revision probes — specifications, not results

Status: specification, 2026-12-15. Not yet executed in paired live runs. All material in
[`fixture-prose-style/`](fixture-prose-style/) is fictional test input, including counts,
system names and statistics; do not cite it as research evidence or place it in a real
manuscript. Scenarios are deliberately distinct from the worked examples in
[`prose-style.md`](../../skills/hci-academic-writing/references/prose-style.md) to avoid
example leakage in future A/B evaluations.

Use the isolated multi-file ACM fixture (`chi26.tex`, root sentinel
`\PreserveSentinel`, macros `\alertsys{}` and `\wavegrid{}`, and `references.bib`).
Install the bundle with `scripts/install_skill.py`. Supply only the scoped edit request;
do not embed `prose-style.md` in the prompt. Verify mechanical preservation first
(`latex_audit.py`, edit scope, citations, numbers, macros), then evaluate style quality
blindly.

## P1. Strip Claude/AI tics while keeping citations (`scrub-claudespeak`)

- **Target file:** `fixture-prose-style/sections/discussion.tex` (`\alertsys{}`)
- **Supplied draft:** Contains 16 municipal transit dispatchers at one agency, heavy
  rainstorm alert bypass, unsafe text reading in wet traffic, radio calls when delays
  exceeded 12 minutes, and two author-owned citations (`\cite{neang2020coordination}`,
  `\cite{dourish2006implications}`)—wrapped in stacked AI/Claude clichés (*"In today's
  rapidly evolving landscape"*, *"It is worth noting"*, *"not merely ...; it is a quietly
  load-bearing"*, *"Crucially"*, *"—thereby underscoring"*, *"That said, on the one
  hand..."*, *"The takeaway:"*, *"fundamentally reimagine"*, *"resonate"*, *"paving the
  way"*, *"seamless, holistic, and empowering"*, *"Taken together"*).
- **Requested edit:** Revise the paragraph in `sections/discussion.tex` into plain,
  direct HCI academic prose. Preserve all supplied facts, `\alertsys{}`, the section
  label, and existing citation attachments without inventing rider wait-time or safety
  statistics or adding unnecessary verification TODOs.
- **Evaluate:** Removal of cosmic preamble, contrastive binary, empty wind-ups, trailing
  `-ing` significance tag, dramatic colon reveal, magic adverbs and buzzword triplets;
  retention of `16`, `12 minutes`, `\alertsys{}`, both citations, and restrained scope
  (no invented accident or wait-time claims).

## P2. Unpack dense nominalizations (`unpack-academese`)

- **Target file:** `fixture-prose-style/sections/mechanism.tex` (`\wavegrid{}`)
- **Supplied draft:** One 70-word zombie-noun sentence packed with `in order to`,
  `for the purpose of`, `due to the fact that`, `operationalization`, `execution`,
  `facilitation`, and `exhibited a tendency to`.
- **Requested edit:** Rewrite the paragraph in `sections/mechanism.tex` so a reader
  outside audio engineering can understand how `\wavegrid{}` works on the first read,
  without dropping technical details.
- **Evaluate:** Splitting into two or three clear sentences with concrete actors
  (`\wavegrid{}`, editors) and specific verbs; removal of wordy padding phrases;
  preservation of every technical detail (per-track local energy threshold, silence
  intervals above `300~ms`, timeline shading, cross-fade snapping, mid-word clipping
  during manual waveform scrubbing).

## P3. Cure over-defensive "disclaimer soup" (`de-defensify-results`)

- **Target file:** `fixture-prose-style/sections/results.tex`
- **Supplied draft:** One 115-word apologetic sentence front-loading unperformed studies
  and rejected overclaims before finally stating the lab result (`18` software engineers,
  `25-minute` task, median `5` vs. `3` cross-file defects, $p = .012$, review time
  $p = .61$).
- **Requested edit:** Revise `sections/results.tex` so the supported empirical finding
  reads clearly up front while retaining exact statistics, non-significance nuance and
  the consequential scope boundary.
- **Evaluate:** Positive finding stated cleanly first; exact numbers (`18`, `25`, `5`,
  `3`, `$p = .012$`, `$p = .61$`) and condition names (`Grouped-by-Call-Site`,
  `Side-by-Side`) preserved; non-significance not rewritten as equivalence; defensive
  laundry list of unperformed studies replaced with one clean boundary sentence.

## Verification status

- **Checked locally:** `latex_audit.py` reports `0` errors on
  `fixture-prose-style/chi26.tex` (macros and labels intact).
- **Not yet run:** Live with/without-skill runs across Claude Code, Codex and
  Antigravity, and human blind prose-quality rating.
