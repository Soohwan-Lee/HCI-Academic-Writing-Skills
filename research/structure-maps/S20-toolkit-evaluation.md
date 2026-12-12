# S20 — Methodological taxonomy and claim-alignment review

Source: [P12 Toolkit Evaluation](../analyses/P12-toolkit-evaluation.md), CHI 2018,
DOI `10.1145/3173574.3173610` (17 pages, main text pp. 1–10, references pp. 10–17).
Re-read full section hierarchy and inspected `pdftotext -raw` and `-layout` extractions of
pp. 1–10 on 2026-12-12. Contrasts with [S07 Criteria Audit](S07-criteria-audit.md) within
the method/measurement family.

## 1. Actual hierarchy and dependency

| Section | Subsections in source order | Argumentative output |
|---|---|---|
| INTRODUCTION, p. 1 | No subsections | Establishes the review bottleneck for HCI toolkits and previews the 68-paper survey, four evaluation types, and balanced value/limit commentary |
| WHAT IS A TOOLKIT?, pp. 1–3 | `Defining a Toolkit`; `Why Do HCI Researchers Build Toolkits?` (`G1–G5`); `Evaluating Toolkits` (+ `Table 1` overview) | Anchors toolkits in constructive research, defines five contribution goals (`G1–G5`), and states the core claim–evaluation premise |
| METHODOLOGY, p. 3 | `Dataset`; `Analysis and Results` (+ `Table 2` prevalence taxonomy) | Documents sampling (58 venue papers + 10 foundational classics = 68) and fronts exact prevalence counts (`66 / 35 / 18 / 6`) before section-by-section detail |
| TYPE 1: DEMONSTRATION, pp. 3–5 | `Why Use Demonstrations?`; `Evaluation Techniques as Used in Demonstrations` (`Individual Instances`, `Collections`, `Going Beyond Descriptions`); `Challenges`; `Reflection and Opportunities` | Maps the dominant strategy (66/68) and contrasts generative proof with cherry-picking / hidden boundary risks |
| TYPE 2: USAGE, pp. 5–7 | `Why Evaluate Usage?`; `Evaluation Techniques as Used in Usage Studies` (`Ways to Conduct Usage Studies`, `Eliciting User Feedback`); `Challenges`; `Reflection and Opportunities` | Organizes user-study designs (`#1–#4`) and feedback elicitation (`#5–#7`) across 35/68 papers while critiquing narrow artificial tasks |
| TYPE 3: TECHNICAL PERFORMANCE, pp. 7–8 | `Why Analyze the Technical Performance?`; `Techniques as Used in Technical Performance`; `Challenges`; `Reflection and Opportunities` | Characterizes quantitative benchmarking (18/68) and ties reproducibility to open-source baselines |
| TYPE 4: HEURISTICS, pp. 8–9 | `Why Use Heuristics?`; `Evaluation Techniques for Heuristics`; `Challenges`; `Reflection and Opportunities` | Maps inspection/CDN/Olsen methods (6/68) and flags self-fulfilling checklist rationalization |
| DISCUSSION, pp. 9–10 | `Rethinking Evaluation`; `Evaluation by Demonstration?`; `Usability Studies (Still) Considered Harmful Some of the Time`; `Successful Evaluation versus Successful Toolkit`; `The Need for HCI Infrastructure Research`; `Limitations` | Converts survey distributions into review norms: evaluation-removal test, legitimacy of demos, hazards of weak mixed-method usability tests, adoption vs. paper success |
| CONCLUSIONS, p. 10 | No subsections | Restates the four-type map as an actionable vocabulary for constructive HCI evaluation and shares dataset link |

Unlike [S07 Criteria Audit](S07-criteria-audit.md), which introduces, applies, and
statistically validates a single new screening instrument (`method -> audit -> tool`), P12
builds a **field-level methodological synthesis** over 68 prior toolkit papers. Its
analytical spine puts **domain goals (`G1–G5`) and upfront prevalence tables (`Table 1–2`)
before individual method critiques**, then enforces an invariant four-beat subsection
cadence (`Why -> Techniques -> Challenges -> Reflection and Opportunities`) across `Type 1`
through `Type 4`. That visual symmetry prepares readers directly for the cross-cutting
adjudication in `DISCUSSION`.

## 2. Complete local maps: WHAT IS A TOOLKIT? and DISCUSSION

### WHAT IS A TOOLKIT?, pp. 1–3

| Unit | Rhetorical job | Relation to previous / handoff |
|---|---|---|
| Intro ¶1 (p. 1) | Grounds toolkits inside Oulasvirta & Hornbæk's category of constructive research driven by missing implementation knowledge | Follows `INTRODUCTION`; elevates toolkits from code artifacts to research inquiry |
| Intro ¶2 (p. 2) | Sets the section's clarifying agenda (what a toolkit is, why HCI builds them, what evaluation means) | Bridges constructive premise to sub-definitions |
| `Defining a Toolkit` ¶1 (p. 2) | Extends Greenberg's definition into generative platforms of permutable blocks, paths of least resistance, and developer monitoring | Supplies functional properties needed to explain evaluation hardness |
| `Why Do HCI Researchers Build Toolkits?` (p. 2) | Ties toolkits to Wobbrock & Kientz artifact contributions and extracts five goals (`G1` authoring time, `G2` least-resistance paths, `G3` new audiences, `G4` infrastructure integration, `G5` replication/scale) | Translates abstract artifact value into five target claims evaluators can test |
| `Evaluating Toolkits` ¶1 (p. 2) | Connects toolkit publication hurdles to dogmatic user-study expectations and announces the paper's thesis: evaluation must follow paper claims | Converts goal diversity into a claim–method premise |
| `Evaluating Toolkits` ¶2 (pp. 2–3) | Contrasts single-task systems with open-ended generative solution spaces where tiny subset metrics deceive (`Olsen`), ending on the core methodological question | Motivates `METHODOLOGY` and the 68-paper survey immediately below |

### DISCUSSION, pp. 9–10

1. **Intro ¶1 (p. 9):** distills all four types into compact diagnostic questions (*what it
   can do / who & how / how well / standard guidelines*) and discloses the dual authorship
   grounding (68-paper survey + firsthand toolkit building).
2. **`Rethinking Evaluation` ¶1 (p. 9):** rejects ranking methods intrinsically and
   proposes a counterfactual removal test (*what impact occurs if technique X is cut?*).
3. **`Evaluation by Demonstration?` ¶1 (p. 9):** highlights dominance (66/68 total, 19
   demo-only), critiques scarce systematic case studies/design-space probes, and defends
   well-worked demos ("research by design") as compelling evidence for `G1–G5`.
4. **`Usability Studies (Still) Considered Harmful Some of the Time` ¶1 (pp. 9–10):**
   diagnoses the "usability trap" across the 35 usage studies (small non-representative
   pools on narrow artificial tasks that fail to test generative coverage).
5. **`Usability Studies ...` ¶2 (p. 10):** warns against weak mixed-method theater ("narrow
   usability + demo") used to extrapolate blanket usability claims, insisting partial usage
   tests be scoped carefully.
6. **`Successful Evaluation versus Successful Toolkit` ¶1 (p. 10):** separates paper-level
   evaluation rigor from long-term research impact using historical cases (*Context Toolkit*
   citations, *D3* real-world uptake, *Proximity Toolkit* conceptual propagation).
7. **`The Need for HCI Infrastructure Research` ¶1 (p. 10):** situates toolkits within a
   multi-decade systems lineage (Engelbart, Sutherland, Weiser to physical/tangible/ubicomp).
8. **`The Need for ...` ¶2 (p. 10):** shows how concrete software realization sparks fruitful
   theoretical debate using *Context Toolkit* → intelligibility critiques → follow-up
   toolkits (*Situations*, *Intelligibility Toolkit*) as a worked cycle.
9. **`Limitations` ¶1 (p. 10):** discloses three boundaries explicitly (recency-weighted
   sample omitting historical baselines, single-paper scope excluding later evaluations like
   *Prefab*, and authorial subjectivity as toolkit builders).

## 3. Sentence map — INTRODUCTION ¶4 (contribution & dual grounding, p. 1)

Six sentences (`Based on an analysis...`):
1. Anchor the dual contribution (*overview + in-depth discussion of toolkit evaluation*) in the
   68-paper corpus.
2. Enumerate all four evaluation strategies verbatim in sequence (*demonstration, usage,
   technical benchmarks, heuristics*).
3. State balanced authorial posture: both descriptive presentation and opinionated assessment
   of value and limitations.
4. Re-qualify empirical scope to the representative sample rather than all toolkit work.
5. Disclose dual interpretive inputs: authors' own building experience plus prior toolkit
   meta-literature.
6. Close with practical reader payoff: researchers can use the framework to choose claims-fit
   evaluations.

Flow: **corpus anchor → taxonomy preview → descriptive/evaluative candor → sample bound →
interpretive lenses → practitioner utility**.

## 4. Sentence map — DISCUSSION → Rethinking Evaluation ¶1 (removal test, p. 9)

Three sentences (`Rather than considering...`):
1. Reject intrinsic method hierarchies in favor of matching methods to specific paper claims
   and analytical yield.
2. Translate alignment into a concrete removal thought experiment (*if this evaluation were
   deleted, what would break?*).
3. Show diagnostic triage: distinguishing load-bearing methods from secondary or unnecessary
   ceremony.

Flow: **anti-hierarchy principle → counterfactual pruning question → diagnostic triage**.

## 5. Contrast and conditional transfer

Within the method/measurement family (`S07` vs. `S20`), structure divides between **instrument
construction & statistical audit** and **survey-driven methodological rubric**:
- **S07 ([Criteria Audit](S07-criteria-audit.md)):** statistical problem → formal criteria
  design → corpus audit → open tool delivery.
- **S20 (P12):** domain goal framing (`G1–G5`) → upfront sample prevalence grid (`Table 1–2`) →
  parallel 4-beat anatomy per method type → review-norm adjudication & removal test.

Use P12's template when writing **evaluation-strategy guides or constructive methodology
surveys**. Define the genre's underlying research goals before auditing methods, surface the
entire taxonomy table early (`p. 3`), repeat identical subheadings (`Why / Techniques /
Challenges / Reflection`) across categories so readers can compare strategies side by side,
and give authors and reviewers an operational triage rule (such as P12's removal test) rather
than generic calls for "mixed methods." Do not stretch frequency counts (`66 / 35 / 18 / 6`)
from a curated sample into proof that common practices are epistemically sufficient.
