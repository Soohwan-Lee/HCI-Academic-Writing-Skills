# S18 — Construct-harmonizing methodological review and reporting framework

Source: [P62 Fitts' Law in 3D Extended Reality](../analyses/P62-fitts-review.md), CHI 2025,
coauthor-hosted proceedings PDF (25 pages, main text pp. 1–16, appendices pp. 20–25,
DOI `10.1145/3706598.3713623`). Re-read full section hierarchy and inspected
`pdftotext -raw` extractions of pp. 1–16 and 20–25 on 2026-12-12. Although the paper
uses the word "meta-analysis," its actual quantitative synthesis reports descriptive
distributions, counts, and trends rather than inverse-variance pooled treatment effects.

## 1. Actual hierarchy and dependency

| Section | Subsections in source order | Argumentative output |
|---|---|---|
| 1 Introduction, pp. 1–2 | No subsections | Wide XR Fitts use → ISO variation & inconsistency → need for cohesive cross-study synthesis and actionable framework |
| 2 Related Work, pp. 2–3 | No subsections (equations 1–9 + 2D/3D Fitts survey recap) | Supplies mathematical definitions (`ID`, `TP`, `W_e`), ISO 9241 context, and scope left unexamined by prior XR surveys |
| 3 Motivation and Objectives, p. 3 | No subsections (+ Figure 1 publication curves + 5 objectives) | Quantifies field growth across 4 libraries and turns §2 prerequisites into five review tasks |
| 4 Methodology, pp. 3–5 | `4.1 Information Sources`; `4.2 Search Strategy, Selection Process, and Eligibility Criteria` (`4.2.1`–`4.2.3`); `4.3 Data Collection Process and Measures`; `4.4 Risk of Bias and Certainty Assessment`; `4.5 Synthesis Methods` | Reports PRISMA-2020 screening (1,957 → 1,426 → 404 → 119 papers / 122 studies), construct merging/exclusion rules, self-critiqued bias limits, and metric prioritization |
| 5 Results, pp. 5–12 | `5.1 Fitts' Variations`; `5.2 Fitts' Applications` (`5.2.1`–`5.2.3`); `5.3 Environment`; `5.4 Measures` (`5.4.1`–`5.4.3`); `5.5 Task Design` (`5.5.1`–`5.5.2`); `5.6 Participants` (`5.6.1`–`5.6.2`) | Organizes 122-study distributions by experimental facet rather than paper-by-paper summaries |
| 6 Discussion, pp. 12–15 | `6.1 Variability and Inconsistency`; `6.2 Trends`; `6.3 Recommendations and Insights`; `6.4 Open Problems and Considerations` | Diagnoses comparability failure, contextualizes normative reference ranges, delivers 7 structured recommendations, and notes untested ISO 3D validity |
| 7 Conclusions, p. 15 | No subsections | Summarizes variability, demographic gaps, and reporting-framework utility |
| Appendices A & B, pp. 20–25 | `A` Table 7 (3D Fitts equations); `B` Table 8 (4-stage study checklist) | Converts synthesis into an actionable equation selector and stage-by-stage design/reporting checklist |

Unlike S17 ([Queer HCI Review](S17-queer-review.md)), which omits a standalone Related
Work section, P62 places `§2 Related Work` and `§3 Motivation and Objectives` upfront
because readers cannot understand extraction choices (`W_e`, `ID_e`, Shannon vs. Welford,
throughput formulas) without first seeing the equations and measurement debates. Keeping
`§4.3` construct rules and `§4.5` prioritization rules explicit makes cross-study
percentages interpretable. Separating descriptive trends (`§5` & `§6.2`) from operational
framework rules (`§6.3` & Appendix B) keeps what is common distinct from what is
justified; where the paper turns observed modal values (e.g., ID 2–4.5 bits) into norms,
`P62-fitts-review.md` flags that as an author recommendation rather than validated truth.

## 2. Complete local maps: §4.3 Data Collection and §6.3 Recommendations

### §4.3–§4.5 Extraction, Bias and Synthesis Rules, pp. 5

| Unit | Rhetorical job | Relation to previous / handoff |
|---|---|---|
| `4.3` ¶1 (p. 5) | States extraction variables (Table 1), bounds chart digitization to axis granularity, explains manual peer-reviewed extraction, and describes 2-cycle schema building | Follows `4.2.3` inclusion of 119 papers / 122 studies; grounds data reliability |
| `4.3` ¶2 (p. 5) | Establishes semantic merge rules (e.g., throughput ≈ index of performance) vs. strict exclusion rules (accuracy ≠ error rate; total time ≠ movement time) | Protects construct validity across inconsistent primary terminology |
| `4.4` ¶¶1–2 (p. 5) | Discloses duplication risk, human temporal drift, lack of primary-study experimental quality appraisal, and reliance on peer-reviewed reported values | Bounds certainty before synthesis |
| `4.5` ¶¶1–2 (p. 5) | Defines spreadsheet consolidation (`study` row unit, `0.5` partial weighting for mixed reporting) and popularity-based priority for dual-metric papers | Explains denominator handling and bridges directly to §5 Results |

### §6.3 Recommendations and Insights, pp. 14–15

1. **¶¶1–2 (p. 14):** diagnoses core reporting gaps (unjustified formulas, inconsistent
   units, missing demographics) and explains why they block synthesis.
2. **¶3 (p. 14):** pivots from passive "documentation of past practice" to structured
   standardization and introduces Appendix Table 8.
3. **¶¶4–10 (seven bolded recommendation blocks, pp. 14–15):** covers standardized
   frameworks, consistent units/scales, task designs/ID ranges, feedback documentation,
   regression reporting, inclusive demographic tables, and protocol/data sharing.
4. **¶¶11–12 (p. 15):** allows justified departures from the framework (citing a layout
   modification case) and closes with the transition from ad-hoc studies to transparent
   comparability before §6.4 Open Problems.

## 3. Sentence map — §4.3 ¶1 (extraction precision boundary, p. 5)

Five sentences:
1. State the extraction objective for Fitts' methodology variables.
2. Point readers to the complete variable schema (Table 1).
3. Bound chart-read values explicitly to ranges supported by axis granularity.
4. Justify manual, peer-reviewed extraction from heterogeneous study presentations.
5. Describe the two-cycle workflow (initial variable capture/framework creation followed
   by formatted synthesis).

Flow: **goal → schema pointer → measurement precision limit → human-extraction
rationale → staged execution**. S3 prevents spurious precision when extracting from
published plots rather than raw tables.

## 4. Sentence map — §4.3 ¶2 (construct harmonization, p. 5)

Five sentences:
1. Identify inconsistent naming across primary studies using throughput / index of
   performance as an example.
2. State the merge rule: combine differing labels that refer to the exact same construct.
3. State the converse exclusion rule: reject similarly named metrics that do not map to
   target constructs.
4. Illustrate exclusion with error rate vs. accuracy (unreliable cross-study conversion).
5. Illustrate a second inclusion/exclusion boundary with movement time (including
   selection time, excluding total task completion time).

Flow: **terminology problem → merge criterion → exclusion criterion → worked example 1 →
worked example 2**. Cohesive pairing of inclusion and exclusion rules eliminates vague
"we cleaned the data" claims without needing artificial transitions.

## 5. Contrast and conditional transfer

Across the three mapped reviews (`S06`, `S17`, `S18`), structure follows the **synthesis
goal**:
- **S06 ([Digital Legacy](S06-digital-legacy.md)):** thematic findings → relational
  lifecycle model → edge-case interrogation → agenda.
- **S17 ([Queer HCI](S17-queer-review.md)):** language policy → timeline → peripheral
  discourse (RQ2) → focal genres (RQ1) → audience-split provocations/recommendations.
- **S18 (P62):** mathematical prerequisites → PRISMA screening + construct-harmonization
  rules → facet-by-facet descriptive distributions → comparability diagnosis + checklist
  appendices.

Use P62's spine for **methodological or benchmark reviews** evaluating experimental
consistency across empirical studies. Keep publication counts distinct from study
counts (119 vs. 122), disclose chart-digitization granularity and absent risk-of-bias
appraisals explicitly, separate descriptive aggregation from formal pooled-effect
meta-analysis, and justify normative recommendations on inferential grounds rather than
treating frequent past choices as optimal.
