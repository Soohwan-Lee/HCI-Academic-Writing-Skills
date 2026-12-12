# S15 — Sequential elimination funnel across four empirical steps

Source: [P55 Understanding Touch](../analyses/P55-understanding-touch.md), CHI 2011,
author-lab PDF (10 pages, DOI `10.1145/1978942.1979308`). Re-read full hierarchy and
inspected `pdftotext -raw`/`-layout` extractions of pp. 1–10 on 2026-12-12. Headings
below match source capitalization/hierarchy; Step 1–4 subheadings (`Task`, `Participants`,
etc.) are unnumbered in the source. This is an explanatory multi-study quantitative
architecture, not a recipe for independent replications or engineering-first systems.

## 1. Actual hierarchy and dependency

| Section | Subsections in source order | Argumentative output |
|---|---|---|
| Introduction, pp. 1–2 | No subsections | Establishes contact-area assumption → systematic offsets in prior work → question of how users actually target |
| Understanding Touch, pp. 2–3 | `An example and preview of findings`; `Procedure` (Steps 1–4); `Contribution` | Defines mental vs. conceptual models (Figure 2), previews the `projected center model`, lays out the 4-step pipeline, and states scientific vs. engineering scope |
| Related Work, p. 3 | `Touch technologies and determining contact points`; `Targeting aids`; `Modeling pointing`; `Early Models of Touch and the Role of Finger Posture` | Separates contact-area vs. camera sensing, UI workarounds, Fitts-law assumptions, and posture offsets |
| Step 1: User Interviews, pp. 4–5 | `Task & Procedure`; `Participants`; `Results` (`Contact Area`, `Visual Feedback`); `Discussion` | Surfaces candidate mental models while demonstrating why introspection alone cannot validate them |
| Step 2: Picking Candidate Models, pp. 5–6 | No subsections | Operationalizes 7×7 top-down visual half models (plus contact-area baseline) using overhead camera features |
| Step 3: Eliminating Models, pp. 6–8 | `Step 3a: Eliminating Models Using Finger Roll&Pitch`; `Step 3b: Eliminating Models: Head Parallax` (each with Task/Apparatus/Participants/Results/Discussion) | Progressively prunes unsupported horizontal/vertical half models across finger posture and head parallax |
| Step 4: Evaluating the Models, pp. 8–9 | Intro; `Task`; `Study design`; `Apparatus`; `Participants`; `Results`; `Merging Models` | Collects fresh data with higher trial repetitions to reduce noise and test merged full models |
| Implications for Engineering, p. 10 | `High-precision input with a much simpler device` | Adds spread back in to translate mental-model offsets into minimum button sizes and simpler camera-outline hardware prospects |
| Conclusions, p. 10 | No subsections | Recaps scientific explanation first and camera-based hardware implication second |

This paper explicitly organizes sections as a **dependency funnel** rather than one
consolidated Methods → Results block. Step 1 is bounded to hypothesis generation; Step 2
depends on Step 1's visual-cue leads; Step 3a and 3b prune candidates; Step 4 cannot
reuse Step 3 data because selection already consumed those observations. Moving
`Implications for Engineering` before `Step 4` would lose the offset-plus-spread
distinction that explains why `oc & t` becomes a manufacturable alternative.

## 2. Complete local maps: Step 1 (pp. 4–5) and Step 4 (pp. 8–9)

### Step 1: User Interviews (epistemically bounded elicitation), pp. 4–5

| Unit | Rhetorical job | Relation to previous / handoff |
|---|---|---|
| Intro ¶1 (p. 4) | States interview purpose, qualifies introspective access, and limits target output to candidate elements for later filtering | Follows `Related Work` figure of systematic offsets; sets modest epistemic boundary |
| `Task & Procedure` ¶¶1–3 (p. 4) | Details paper crosshair trials, five posture combinations, and non-leading interview/drawing probes | Creates shared targeting awareness before asking participants to verbalize |
| `Participants` (p. 4) | Reports sample size (30), gender count, age range, and local recruitment | Documents who generated the verbalizations |
| `Results` ¶¶1–2 (p. 4) | Notes widespread hesitation (4 intuitive) and device-learned aiming accounts (6 participants) | Shows variability before thematic split |
| `Contact Area` ¶¶1–3 (p. 4) | Contrasts 26 verbal mentions of contact area against inaccurate contact-area drawings | Uses drawing discrepancy to confirm limited introspective access |
| `Visual Feedback` ¶¶1–3 (pp. 4–5) | Documents 13 visual-cue reports (nail edges, 3D projections, nail spots) | Supplies the positive clue motivating top-down camera models |
| `Discussion` ¶1 (p. 5) | Makes an explicit educated guess narrowing candidate models to top-down visual features | Connects 13 visual / 6 projection mentions to design scope |
| `Discussion` ¶2 (p. 5) | States that pointing studies must confirm or falsify this guess (unlike directly observable phenomena) | Hands the pruned conceptual space directly to `Step 2` |

### Step 4: Evaluating the Models (independent verification), pp. 8–9

| Unit | Rhetorical job | Relation to previous / handoff |
|---|---|---|
| Intro ¶1 (p. 8) | Prohibits reusing Step 3 data (model selection bias) and diagnoses earlier low-repetition noise | Earns a fresh study after Step 3b's pruning list (Figure 16) |
| Intro ¶2 (p. 8) | Explains increased repetitions (4 × 2 blocks = 8) to isolate systematic offsets from fat-finger spread | Links methodological problem to specific design change |
| `Task`, `Study design`, `Apparatus`, `Participants` (p. 9) | Adapts 3b conditions (between-subjects roll/pitch split, 192 trials, ≤40 min) with a fresh 12-person sample | Establishes independent experimental sample and manageable load |
| `Results` (p. 9) | Confirms half-model error reductions (horizontal 15% vs. vertical 60%) consistent with Step 3 | Verifies stability before re-combining dimensions |
| `Merging Models` ¶¶1–2 (p. 9) | Rejoins half models into full models and tests significance against contact area (ANOVA + Bonferroni post-hoc) | Moves from separate x/y dimensions to full 2D targeting model |
| `Merging Models` ¶¶3–4 (p. 9) | Connects best full model (`oc & t|b`) back to the Introduction's `projected center model` and summarizes the 4 mm → 1.6 mm reduction | Closes the scientific funnel and hands off to engineering metrics (`spread`) |

## 3. Sentence map — Step 1 intro ¶1 (p. 4)

Three sentences:
1. State the interview study's learning objective (learn users' mental models by interview).
2. Immediately qualify participants' ability to rationalize low-level motor behavior and
   narrow the goal to generating candidate elements.
3. Explain why inaccurate models are harmless here: later experimental steps will eliminate
   them.

Flow: **purpose → epistemic limit and narrowed output → downstream check**. Placing
S2–S3 at the opening of Step 1 prevents readers from reading qualitative self-reports as
claims of perceptual truth.

## 4. Sentence map — Step 4 intro ¶1 (p. 8)

Three sentences:
1. State the final study's objective (evaluate the surviving half models).
2. Rule out reusing Step 3 data because those data already learned and eliminated the
   candidate set.
3. Add a measurement-precision reason: earlier conditions had too few trials to separate
   systematic offsets from fat-finger random spread.

Flow: **new study goal → data-independence warrant → statistical/precision warrant**.
Every sentence converts an unresolved epistemic gap from Step 3 into a concrete
methodological requirement for Step 4.

## 5. Contrast and conditional transfer

Unlike S04 ([Group Experiment](S04-group-experiment.md)), which runs one controlled
intervention study and analyzes mechanisms post-hoc in Discussion, P55 acts as a
**multi-study inference funnel** (`Hybrids / multiple studies` family): qualitative
interviews generate candidates → feature operationalization → two elimination experiments →
fresh high-repetition evaluation → separate engineering translation.

Use this architecture when an investigation genuinely advances across dependent stages
where each study resolves a distinct inferential gap left by the previous stage. State
each step's epistemic output and what it cannot yet prove, never reuse selection/tuning
data for final confirmation without flagging circularity, and keep scientific explanation
distinct from downstream engineering performance assumptions.
