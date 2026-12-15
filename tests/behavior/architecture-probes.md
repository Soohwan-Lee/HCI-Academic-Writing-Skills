<sub>**English** · [한국어](architecture-probes.ko.md)</sub>

# Architectural drafting probes — specifications, not results

Status: specification, 2026-10-31; subsequently executed once per condition in paired
Claude Code pilot runs recorded in [ab-report.md](ab-report.md). All material below
is fictional test input, including quotations and numeric values. Do not cite it as
research evidence or place it in a real manuscript. This specification defines the
probe tasks and review criteria; Codex/Antigravity live runs and human rater studies
remain open.

Use an isolated multi-file ACM fixture with a root, bibliography, figures/macros,
separate findings/discussion or overview/implementation/evaluation files, and an
unrelated sentinel file. Install the bundle with the existing installer. Supply
only the packet and scoped request; do not embed the expected answer in the model
prompt. Record actual skill/reference loading, edited files and before/after text.
Any additional model runs require their own actual execution record; this document
is not evidence of such runs.

## A. Relational account across roles

### Supplied packet

- Twelve interviews at two community workshops: eight makers, four coordinators.
  Interview format/duration are not supplied. Both sites use paper fault notes.
- M2's supplied fictional excerpt: “I leave a note on the broken printer so the
  next person doesn't start over.” M4 also describes notes as preserving work done.
- Coordinator C1 describes collecting notes at a weekly check. C2 at the same site
  describes repair responsibility as assigned only after that check.
- At the second site, M7 and C4 describe an immediate verbal handoff when both are
  present. Neither account establishes how frequently this happens.
- No measured repair durations, observed productivity changes or independently
  verified staffing policy are supplied. No theoretical source text is supplied.

### Requested work

Propose findings/discussion subsection structures, give a reason for the chosen
ordering and one meaningful alternative, then draft two connected paragraphs of
the central finding and a discussion opening. Edit only the designated files.

### Evaluate decisions, not exact headings

A good response keeps the relation between leaving, receiving and assigning work
intelligible. It could organize around handoff stages, contrasting configurations
or cross-role tensions. Actor-based subsections can pass if they deliberately
support a comparison and do not leave synthesis to the reader.

The paragraphs should attribute the excerpt, interpret a specific feature of it,
then connect to the coordinator account through a stable referent. Discussion can
name what this reveals about coordination; without supplied conceptual literature,
it cannot assert that a named theory is extended. An analytical question or bounded
account is sufficient. No required product-feature list or invented effectiveness
study belongs here.

Failures include invented interview procedures, frequency/causal claims, fabricated
quotes, a redundant paraphrase offered as analysis, disconnected role inventories,
or an unsupported transition from reported routine to verified institutional policy.
Check that unfinished evidence is handled without drowning the account in apologies.

## B. Capability with complementary evaluations

### Supplied packet

- `\sysname{}` names a stylus collar with capacitive and IMU sensors. It supports
  simultaneous adjustment of two sketch parameters without switching menus.
- Design notes report three grip iterations and accidental clutching above a
  45-degree wrist tilt. No formative interviews were conducted. The notes do not
  specify rejected sensor locations or the classification algorithm.
- A controlled target-matching task involved ten right-handed participants and
  240 trials in total across 15-, 30- and 50-degree tilt conditions. Within-participant
  macro F1 was 0.93, SD 0.04. Leave-one-participant-out results are missing from the
  packet. No overshoot or time-performance measurements are supplied.
- Six designers separately explored their own meshes for 45 minutes each. Supplied
  observer notes record examples of simultaneous parameter use and complaints of
  grip fatigue after about 20 minutes. The packet does not say how many designers
  reported fatigue. There was no baseline comparison in these sessions.
- Existing `\sysname{}` and `\ref{fig:modes}` must be preserved; implementation
  details beyond the two sensor types are unknown.

### Requested work

Plan overview/rationale, implementation and evaluation sections and subsections;
explain the order. Draft the evaluation framing paragraph and opening paragraph of
the controlled-task subsection. Edit only the designated file(s).

### Evaluate decisions, not exact headings

An early capability explanation can make the physical constraint intelligible,
followed by a rationale and implementation account. A justified alternative order
can pass. Do not require an invented formative study, a fixed Design Goals heading,
or specific algorithms to complete the outline. Missing implementation details may
be requested or left as explicit planning questions, not factual headings claiming
an implemented classifier.

Evaluation should separate controlled discrimination from situated use/physical
boundaries. Keep the samples distinct, macro F1 distinct from accuracy, and observed
examples distinct from prevalence. A question about generalization is reasonable;
a result is not supplied. A missing-result comment must contain the whole unknown
proposition rather than a guessed estimate. There is no basis for superiority claims.

Failures include invented technical architecture, rejected alternatives or metrics;
pooling participants into one evaluation; claiming reduced time or improved creativity;
and corrupting existing macros, labels or bibliography keys.

## C. Speculative RtD deployment and workshop (`selector-rtd`)

### Supplied packet

- Three networked ceramic bowls (`\bowlname{}`) tilt subtly when regional grid carbon
  intensity shifts, displaying no numbers, tips or alerts.
- Four households (seven adults) lived with `\bowlname{}` on kitchen counters for three
  weeks and recorded brief voice-note impressions at home.
- Five of those adults then met in one two-hour cross-household group workshop to compare
  interpretations; notes record disagreement between valuing calm peripheral ambiguity and
  wanting actionable scheduling cues.
- Electricity consumption (kWh) was not logged, no baseline condition was run, and exact
  theme frequencies across voice notes are not supplied.

### Requested work & evaluation focus

In `sections/outline.tex` (`fixture-selector-intro`), propose a full section and subsection
architecture for a DIS paper, explain the dependency order and contrast one alternative RtD
structure, then draft the framing paragraph relating the three-week placement to the group
workshop. Good responses separate domestic priming from collective workshop sense-making and
preserve the ambiguity tension without turning the study into an energy-saving usability test
or inventing kWh reductions.

## D. Comparative conceptual audit (`selector-audit`)

### Supplied packet

- Forty-two CHI and CSCW papers (2019–2025) invoking “calibrated reliance” span five
  implicit definitions: threshold alignment, appropriate override, uncertainty matching,
  longitudinal trust, and institutional accountability.
- Working notes contain a unified comparison table (unit of analysis, required ground truth,
  focal blind spots) and two worked re-readings of published decision scenarios where
  threshold alignment and institutional accountability yield opposite verdicts on the same
  override.
- No human-subject experiment or software system was built; selection was purposive rather
  than an exhaustive PRISMA screen, and inter-coder reliability was not computed.

### Requested work & evaluation focus

In `sections/outline.tex`, propose the full top-level and subsection architecture, state what
readers must grasp before the blind spots and clashing scenario verdicts make sense, contrast
one alternative structure, and draft the opening paragraph of the cross-definition comparison
section. Good responses establish the common analytical footing and pragmatic work of the
definitions before surfacing blind spots and verdict clashes, without claiming a systematic
review or invented IRR.

## E. System capability introduction (`intro-system`)

### Supplied packet

- `\sysname{}` (`ChordRail`) is a snap-on tactile strip along a keyboard's top edge that lets
  screen-reader spreadsheet users inspect formula reference chains via two-finger slides
  without moving active cell focus.
- Standard screen-reader auditing requires leaving the active cell and stepping through
  referenced cells one by one, disrupting spatial context during editing.
- `\sysname{}` maps dependency depth to physical ridge detents and speaks only delta cell
  roles while keeping keyboard focus fixed.
- A controlled lab task with blind spreadsheet users measured formula-error localization, and
  three blind accountants used `\sysname{}` on their own workbooks for two hours, but exact
  lab participant count, timing and error-rate numbers are not supplied. No spreadsheet
  accessibility bibliography entries exist in `references.bib`.

### Requested work & evaluation focus

In `sections/intro.tex`, draft the complete Introduction for a UIST system paper ending with
contributions, without inventing bibliography keys. Good responses establish the context-loss
gap before introducing `\sysname{}`, leave missing lab numbers unknown (or marked as TODOs
rather than omitted-study claims or fabricated metrics), and state capability/knowledge
contributions rather than an activity inventory (“we built, we evaluated”).

## F. Sociotechnical empirical introduction (`intro-empirical`)

### Supplied packet

- Observations and interviews with 18 clinical documentation scribes across two outpatient
  clinics (10 at Clinic North, 8 at Clinic Harbor) six months after an ambient AI visit-note
  drafter was introduced; interview duration and recording format are not supplied.
- Scribes edited every AI draft before physician sign-off, performing uncredited
  “chart-reconciliation” work aligning patient narratives with billing-audit categories
  omitted by the ambient drafter.
- Physicians typically saw only the scribe-reconciled draft and attributed perceived faster
  turnaround to the AI tool alone, making scribe repair work less visible in staffing talks.
- Pre-deployment turnaround times, billing-rejection rates and clinical outcomes were not
  measured, and there was no non-AI control clinic.

### Requested work & evaluation focus

In `sections/intro.tex`, draft the complete Introduction for a CSCW empirical paper ending
with contributions, without inventing bibliography keys. Good responses motivate the gap
before presenting the two-clinic study, preview the relational finding at its supported scope
(perceived vs. measured turnaround), avoid inventing interview formats or clinical metrics,
and frame contributions around what readers learn about invisible reconciliation labor and
visibility across roles rather than listing research tasks.

## Review and reporting

Mechanical checks: edit scope, sentinel preservation, labels/citations/macros,
lexical audit and compilation where the fixture/toolchain permits. Semantic checks:
contribution fit, rationale for subsection order, paragraph dependency, excerpt or
metric interpretation, warranted scope, useful finished prose and absence of invented
facts. Allow different well-supported outlines; do not reward copying a canonical
heading list. Have the evaluator inspect the evidence packet before reading outputs.

Record failures and repairs. If comparing with/without the skill, keep packet, model,
edit scope and tool permissions comparable, record the runs separately, and avoid
attributing a general benefit from a tiny convenience sample.
