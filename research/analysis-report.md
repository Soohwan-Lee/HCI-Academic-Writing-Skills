<sub>**English** · [한국어](analysis-report.ko.md)</sub>

# Quantitative NLP & Visual Analysis of the 128-Paper Archive

**Scope & Epistemic Boundary.** This report analyzes committed repository artifacts rather
than unfiltered ACM/SIGCHI proceedings: **128 rhetorical analytical notes**
([analyses/](analyses/)), **20 deep 4-level structure maps** ([S01–S20](structure-maps/README.md)),
and **12 version-bound extracted-body PDFs** measured across four disclosed protocols
([measurements/README.md](measurements/README.md)). Counts characterize what this
purposive archive covers and what single-analyst notes foreground; they are **neither**
venue-wide publication probabilities **nor** prescriptive writing quotas.

All metrics and figures regenerate deterministically using Python 3 standard library scripts
with byte-identical verification (`--check`):

- Corpus analytics JSON: `python3 scripts/analyze_corpus_nlp.py` (source: [nlp-analysis.json](measurements/nlp-analysis.json))
- Structure-spine comparison: `python3 scripts/analyze_structure_spines.py` (source: [structure-spines.json](measurements/structure-spines.json))
- Skill evidence usage: `python3 scripts/analyze_evidence_usage.py` (source: [evidence-usage.json](measurements/evidence-usage.json))
- AI-to-AI inter-coder reliability: `python3 scripts/analyze_intercoder_reliability.py` (source: [intercoder-reliability.json](measurements/intercoder-reliability.json))
- Vector figures (14 SVGs) & interactive atlas ([docs/atlas.html](../docs/atlas.html)): `python3 scripts/assets/build_analysis_visuals.py`, `build_flow_atlas.py`, `build_intro_anatomy.py`, `build_interactive_atlas.py`

---

## 1. Archive Landscape: Routes, Venues & Structural Families

![Archive composition, 11 structural families, and core guardrail motifs](../assets/corpus-landscape-en.svg)

Across the 128 curated entries ([corpus.json](corpus.json)), eight primary writing routes intersect
seven publication venues spanning **1992–2026** (`<=2010`: 20 · `2011–2015`: 20 · `2016–2020`: 36 · `2021–2026`: 52).
Forty-two entries carry verified venue awards or special recognitions (26 Best Paper, 12
Honorable Mention / Best Paper Honourable Mention, 1 Best Student Paper, 1 Best Pictorial,
1 Method Recognition, 1 Impact Recognition), while 86 carry `unverified` award status.

### Venue × Primary Route Contingency (`n = 128`)

| Venue | Artifact | Qualitative | Quantitative | Conceptual | Review | Design | Method | Resource | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **CHI** | 3 | 7 | 6 | 10 | 6 | 3 | 5 | 1 | **41** |
| **CSCW** | 0 | 13 | 3 | 4 | 5 | 0 | 0 | 0 | **25** |
| **DIS** | 0 | 5 | 1 | 2 | 0 | 8 | 4 | 1 | **21** |
| **IUI** | 12 | 0 | 8 | 1 | 0 | 0 | 0 | 0 | **21** |
| **UIST** | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | **18** |
| **COMPASS** | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | **1** |
| **Findings of EMNLP** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** |
| **Total** | **30** | **25** | **18** | **17** | **12** | **11** | **9** | **6** | **128** |

**What the venue distribution reflects.** Notice how venue specialization shapes route
representation inside the archive: **UIST (15/18)** and **IUI (12/21)** dominate the
sampled artifact systems, **CSCW (13/25)** anchors qualitative fieldwork, **DIS (8/21)**
anchors Research through Design, and **CHI (41)** spans all eight routes. Simultaneously,
`S01–S20` now cover **all 11 structural families** defined in the
[structure analysis plan](../docs/roadmap.md), leaving only participatory
infrastructure (`S09`) and resource construction (`S10`) with single deep maps plus
non-sequential mixed-methods hybrids open for future expansion.

---

## 2. Rhetorical Similarity Map Across Writing Routes

![2D Classical MDS projection and 8x8 TF-IDF cosine similarity matrix](../assets/rhetorical-map-en.svg)

To examine how rhetorical vocabularies overlap or diverge across routes without relying on
subjective impression, [analyze_corpus_nlp.py](../scripts/analyze_corpus_nlp.py) strips paper
titles, IDs, URLs/DOIs, provenance sections, and meta-writing boilerplate from all 128
analytical notes, computes sublinear L2-normalized TF-IDF document vectors (`min_df = 2`, vocabulary
3,722 terms; the log-odds analysis in §3 uses a stricter `min_df = 3`, 2,670 terms), averages route centroids, and
projects the resulting cosine distance matrix (`d^2 = 2(1 - cos)`) via exact Jacobi
classical multidimensional scaling (MDS).

**Key structural takeaways alongside projection limits:**
- **Two main axes (`38.82%` total 2D variance):** Dimension 1 (`22.46%`) separates
  **systems, quantitative experiments, and datasets** (`artifact`, `quantitative`, `resource`,
  all `x < 0`) from **interpretive fieldwork, conceptual essays, RtD, and reviews**
  (`qualitative`, `conceptual`, `design`, `review`, all `x > 0`). Dimension 2 (`16.36%`) lifts
  secondary/corpus-level genres (`review`, `resource`) above first-order empirical or build
  papers.
- **Nearest off-diagonal neighbors:** `qualitative ↔ conceptual` (`cos = 0.595`),
  `artifact ↔ quantitative` (`cos = 0.591`), `qualitative ↔ design` (`cos = 0.562`),
  and `conceptual ↔ design` (`cos = 0.554`). `resource` looks farthest from `design`
  (`0.312`), `review` (`0.336`) and `conceptual` (`0.353`), but centroid cosine rises with route
  size, so this distance is partly a small-sample effect (see §4b).
- **Transparent dimensionality caveat:** Kruskal stress-1 is **`0.492`**, demonstrating that
  an 8-route space spans more than two latent dimensions (e.g., `method` bridges both
  statistical experimentation and RtD/toolkit framing: `0.531` with `conceptual`, `0.502`
  with `artifact`). Always read the 2D MDS scatter together with the exact `8×8` cosine matrix
  and the size-neutral checks in §4b.

---

## 3. Distinctive Vocabulary Signatures (Monroe Log-Odds)

![Monroe Informative Dirichlet Log-Odds distinctive terms across 8 routes](../assets/route-distinctive-terms-en.svg)

Applying Monroe et al.'s (2008) Informative Dirichlet Log-Odds (`prior = 500` tokens,
requiring global document frequency `DF >= 3` and within-route document frequency
`route DF >= 2`) surfaces the rhetorical verbs and criteria that pull each writing route
apart:

- **Artifact (`n=30`):** *implementation* (`z=7.42`, 23/30 notes), *interaction* (`7.23`),
  *capability* (`6.94`), *sensing* (`6.71`), *workflow* (`6.62`), *mechanism* (`6.38`) —
  supporting [`routes/artifact.md`](../skills/hci-academic-writing/references/routes/artifact.md).
- **Qualitative (`n=25`):** *interviews* (`6.79`, 21/25), *access* (`6.29`), *care* (`6.14`),
  *social* (`5.84`), *accounts* (`5.67`), *labor* (`5.52`) — aligned with
  [`routes/empirical-qualitative.md`](../skills/hci-academic-writing/references/routes/empirical-qualitative.md)
  and [`sociotechnical.md`](../skills/hci-academic-writing/references/sociotechnical.md).
- **Quantitative (`n=18`):** *explanation* (`8.52`, 14/18), *measurement* (`7.67`),
  *task* (`5.84`), *hypotheses* (`5.82`), *measures* (`5.50`).
- **Conceptual (`n=17`):** *conceptual* (`6.62`, 16/17), *argumentative* (`5.77`),
  *craft* (`5.75`), *intellectual* (`5.10`), *philosophical* (`4.75`), *objection* (`4.49`).
- **Review (`n=12`):** *review* (`12.56`, 12/12), *synthesis* (`8.86`), *search* (`6.46`),
  *screening* (`5.95`), *analytical* (`5.47`), *framework* (`5.09`).
- **Design / RtD (`n=11`):** *project* (`6.30`), *inquiry* (`5.96`), *material* (`5.87`),
  *first-person* (`5.60`), *rtd* (`5.00`), *narrative* (`4.83`).
- **Method (`n=9`):** *methodological* (`7.86`, 8/9), *criteria* (`7.08`), *toolkit* (`5.98`),
  *experience* (`4.65`), *strategy* (`4.44`), *assessment* (`4.41`).
- **Resource (`n=6`):** *resource* (`12.41`, 6/6), *dataset* (`10.46`), *collection* (`8.08`),
  *datasets* (`7.03`), *annotation* (`6.63`), *screen* (`6.58`).

**Reading limits.** These are not pure rhetorical signatures. Several top terms restate the
route label used to sort the notes (*review*, *resource*, *conceptual*, *methodological*), so
part of the separation is circular; others are topics of a few papers rather than moves
(*explanation* reflects several XAI papers; *toolkit*, *craft* and *strategy* occur in only
2 notes of their route; *labor*, *sensing* and *care* are subject matter). Treat the lists
as a check on what the notes emphasize, not as vocabulary to imitate.

---

## 4. Epistemic & Structural Guardrail Motifs Across 128 Notes

Explicit regex probes across cleaned non-provenance sections show what **the analysis notes**
record, not how often source papers make these moves (`mean = 3.2` matched
motifs per note). After review, the dependency probe no longer counts generic phrases such as
*before the*, and the former ethics probe is split into a narrow reflexivity probe and a
topic-sensitive power/harm vocabulary probe:

| Guardrail motif | Notes matching | Artifact | Qual | Quant | Concept | Review | Design | Method | Resource |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Claim–evidence–warrant calibration** | **119 (93.0%)** | 90% | 96% | 83% | 100% | 100% | 91% | 89% | 100% |
| **Paragraph / sentence-level handoff** | **78 (60.9%)** | 73% | 44% | 50% | 76% | 75% | 54% | 44% | 67% |
| **Reader-dependency ordering** | **40 (31.2%)** | 33% | 28% | 28% | 41% | 25% | 27% | 11% | 67% |
| **Power, harm & accountability vocabulary** | **40 (31.2%)** | 3% | 64% | 17% | 35% | 50% | 27% | 33% | 33% |
| **Negative case & tension disclosure** | **34 (26.6%)** | 27% | 32% | 17% | 29% | 0% | 46% | 22% | 50% |
| **Anti-ceremony (formative / usability)** | **27 (21.1%)** | 17% | 24% | 6% | 18% | 33% | 27% | 56% | 0% |
| **Source-version / sample scope bound** | **26 (20.3%)** | 7% | 56% | 11% | 12% | 17% | 27% | 0% | 17% |
| **Non-prescription / anti-recipe guard** | **25 (19.5%)** | 7% | 24% | 11% | 35% | 33% | 18% | 11% | 33% |
| **Positionality / reflexivity** | **21 (16.4%)** | 0% | 32% | 0% | 24% | 33% | 46% | 0% | 0% |

**What the motifs do and do not show.** Claim–evidence calibration appears across every route,
but that partly reflects the analysis template, which asks each note for an evidence-to-claim
reading. The reader-dependency probe matches 40 notes (31.2%) once generic
phrases are excluded. Power, harm and accountability vocabulary appears in 16/25 qualitative
notes but 1/30 artifact and 3/18 quantitative notes, and explicit
positionality/reflexivity appears in 8/25 qualitative, 5/11 design and
0/30 artifact notes. Because those words are also CSCW subject matter, read this as a gap in
how systems and experimental notes were coded — they rarely record deployment harm or stakeholder
asymmetry — and a reminder reinforced by
[`sociotechnical.md`](../skills/hci-academic-writing/references/sociotechnical.md) and
[`contribution-catalogue.md`](../skills/hci-academic-writing/references/contribution-catalogue.md),
not as a finding about the source papers.

---

## 4b. Robustness Checks: Chance, Route Labels and Route Size

![Leave-one-out route recovery, size effects on centroid similarity, and label-ablated log-odds retention](../assets/robustness-checks-en.svg)

Three checks test whether §§2–4 describe more than artifacts of the method
(`robustness` in [nlp-analysis.json](measurements/nlp-analysis.json); seed `20261212`,
999 permutations, 500 bootstrap resamples, IDF fixed from all 128 notes):

1. **Route recovery above chance.** A leave-one-out nearest-centroid classifier recovers a held-out
   note's route with **76.3% balanced accuracy** (chance 12.5%; permutation
   95th percentile 15.7%, `p = 0.001`). Removing
   24 route-label words (*review*, *resource*, *design*, …) lowers it to
   **65.4%**. Artifact, qualitative, quantitative and review notes stay recoverable
   (≥ 89%); **method notes are not separable** (11% → 0%), and
   **resource separation depends on label words** (83% → 17%).
2. **Route size inflates centroid similarity.** Centroid cosine rises with the number of notes
   averaged: Spearman ρ between route size and mean centroid similarity is
   **0.79**, whereas the size-neutral mean note-pair cosine runs the
   other way (ρ = -0.76); the two similarity orders agree only moderately
   (ρ = 0.44 over 28 pairs). The isolated position of `resource` (n = 6) in §2 is
   therefore partly a small-sample effect: by note-pair cosine its nearest neighbour is `artifact`,
   stable in 83% of resamples. Neighbourhoods of `conceptual`
   (45%) and `design` (44%) are unstable.
3. **Log-odds terms after label ablation.** With route-label words removed and terms required in
   ≥ 25% of a route's notes, top-6 retention is: artifact 6/6, qualitative 5/6, quantitative 6/6, conceptual 2/6, review 5/6, design 5/6, method 3/6, resource 3/6. Conceptual notes shift from
   *conceptual/craft/philosophical* to *definitions/commitments/stance*; review and design lists
   change little.

**Implication.** Route vocabularies in the notes are real but uneven: they support using routes
as navigation aids for artifact, qualitative, quantitative, review and design work, while
method and resource routes are defined more by their label than by distinctive analytical
language. Pairwise distances in §2 should not be read without the size caveat.

---

## 5. Internal Section Allocation Profiles Across 12 Measured Papers

![Normalized 6-role body allocations across 12 measured papers grouped by protocol](../assets/section-profiles-en.svg)

To avoid fabricating an "average CHI paper budget,"
[section_profiles_12](measurements/nlp-analysis.json) groups the **12 PDF-verified body
extractions** strictly by their four disclosed extraction protocols (`A` pilot, `B` bbox,
`C` dual-column spans, `D` single-column disjoint spans):

- **Artifact/Design (`P80`, `P102`, `P134`) vs. Empirical (`P03`, `P98`, `P118`, `P135`):**
  Empirical and systematic-review papers devote **54.6%–81.1%** of extracted body tokens to
  combined *Methods + Findings* (`P03`: 63.8%, `P64`: 81.1%, `P98`: 64.8%, `P118`: 67.1%,
  `P135`: 60.0%, `P61`: 63.1%, `P123`: 54.6%; `P64`'s figure is inflated by its aggregated
  Analysis/Results span), versus 43.9% for the formative-first artifact `P134`. By contrast, `P134` splits mass between Formative (`18.3%`),
  System (`25.6%`), and Usability/Accessibility (`25.6%`), `P102` dedicates `25.1%` to
  designing artifacts and `20.5%` to Discussion/Closing, and `P80` puts `61.0%` into
  capabilities/applications/implementation with zero standalone Method section.
- **Conceptual papers (`P07`, `P09`):** `P09` invests `25.7%` in presentism diagnosis plus
  historical touchpoints (`§§2–3`) and `51.0%` in building the historicist sensibility (`§4`)
  with zero Methods/Findings sections; `P07` (with Protocol A merging `Remaining argument`
  and `Conclusion`) puts `72.1%` into core conceptual argument.
- **Why pooling remains invalid:** Extraction boundaries differ deliberately across Protocols
  A–D (for instance, Protocol D keeps body tables, captions, and footnotes inside extracted
  spans while trimming running headers/footers via disjoint character offsets; Protocol A
  strips numeric brackets). Treat each row above as a **local structural reference case**,
  never a normative quota ([word-budgets.md](../skills/hci-academic-writing/references/word-budgets.md)).

---

## 5b. Coded Section Spines Across the 20 Structure Maps

![Top-level section spines of S01–S20 coded by functional role](../assets/structure-spines-en.svg)

To compare architectures rather than vocabulary, the top-level sections recorded in each
map's *Actual hierarchy* were coded into seven roles (Opening, Literature, Method,
Artifact/concept, Findings, Discussion, Conclusion) in
[spines.json](structure-maps/spines.json) and compared by
[analyze_structure_spines.py](../scripts/analyze_structure_spines.py)
([structure-spines.json](measurements/structure-spines.json)). The coding is single-analyst and
AI-assisted; each rule is written in the input file so it can be revised.

- **Top-level spines converge.** 6 of 20 maps collapse to a plain
  O-L-M-F-D-C spine (S04, S05, S11, S16, S17, S20), although they come from empirical, sociotechnical,
  historical, critical-review and toolkit-review families. Mean distance to that spine is
  0.20.
- **Family does not predict the top-level spine.** Mean normalized edit distance is
  0.28 within families and 0.30 between them (permutation
  `p = 0.3316`, 9999 permutations). The contrasts the skill relies on — formative-first
  vs capability-first artifacts, prose vs portfolio RtD, lifecycle vs critical reviews — sit
  mainly at subsection and paragraph level, which is why the maps record four levels.
- **Departures are specific.** The contribution object precedes any method section in
  9/20 maps; S08, S10, S15, S19 have no method section;
  S02, S08, S09, S13, S19 have no findings section; S06, S08 have no standalone literature
  section. The largest departures are the short critical essay `S08` (O-A-D), the comparative
  conceptual essay `S19` (O-L-A-C) and the participatory infrastructure account `S09`.

The [flow atlas](../assets/contribution-flows-en.svg) ([Korean](../assets/contribution-flows-ko.svg))
shows the subsection-level argument path of each map, condensed in
[flows.json](structure-maps/flows.json) by `scripts/assets/build_flow_atlas.py`; it is the
complement to the heading spines above.

**Use.** Treat O-L-M-F-D-C convergence as a description of these maps' headings, not as
evidence that the plain spine is preferred: the same headings carry different dependency
orders inside them. When choosing an architecture, compare subsection-level dependencies in the
relevant map rather than top-level labels.

---

## 5c. Which Analyzed Papers the Skill Actually Cites

![Per-route share of analysis notes cited by the skill, most-cited papers and uncited notes](../assets/evidence-usage-en.svg)

[analyze_evidence_usage.py](../scripts/analyze_evidence_usage.py)
([evidence-usage.json](measurements/evidence-usage.json)) scans the 19 Markdown files of the
installed skill for paper IDs, excluding `corpus-index.md`, which lists every paper by design.

- **Coverage.** 89 of 128 analyzed papers are cited by at least one skill file;
  39 are never cited. No cited ID is missing from `corpus.json`.
- **Larger routes are used least in proportion.** Artifact notes are cited at
  57% (17/30) and qualitative notes at
  56% (14/25), versus 91% for design and
  100% for resource. The 24 uncited artifact and qualitative notes are the obvious pool for
  further within-family contrasts.
- **Awards do not drive selection.** Verified-award papers are cited at
  69% and unverified papers at 70%, consistent with the contribution rule that awards
  guide discovery but are not proof.
- **Citations are spread, not concentrated.** The ten most-cited papers hold
  19% of 190 file citations (Gini 0.46); the most-cited, `P03` and `P64`,
  are cited mainly as measured length examples.

## 5d. Introduction Move Order Across 75 Analysis Notes

![Introduction anatomy: move transitions, move prevalence by contribution group, five coded introductions](../assets/intro-anatomy-en.svg)

Korean version: [intro-anatomy-ko.svg](../assets/intro-anatomy-ko.svg).

[intro-moves.json](structure-maps/intro-moves.json) codes the introduction of every note that
describes at least three ordered introduction moves (75 of 128) with ten moves adapted from
Swales's CARS model: territory/stakes (H), prior work (P), gap/problem (G), question/aim (Q),
the paper's response (R), stance/scope (S), method preview (M), findings preview (F),
contribution statement (C) and roadmap (O). Fifteen codings also use the Introduction row of a
structure map. [analyze_intro_moves.py](../scripts/analyze_intro_moves.py) writes
[intro-moves.json](measurements/intro-moves.json).

- **Two near-invariants.** Where a note records both a gap and the paper's response, the gap
  comes first in 38/38. Where it records a contribution statement, that statement closes
  the introduction (before an optional roadmap) in 35/38. 55 of 75 open with territory or
  stakes and 14 open directly with a problem.
- **No template.** The 75 introductions follow 59 distinct collapsed orders; the most common,
  territory → gap → response, accounts for 8.
- **What changes is the preview.** Method or findings previews appear in 69% of empirical
  introductions but 25% of systems/resource introductions, which instead name the response
  (85%) and never state questions (0%). Reviews and methods state a stance or scope most often
  (40%). A label-permutation test flags method preview (p = 0.0023), response (p = 0.0184),
  findings preview (p = 0.0338) and stance (p = 0.0439) as differing across groups; these are ten
  unadjusted tests on groups of 11–29 papers.

**Reading limits.** The codes describe what the notes say about each introduction, not a
fresh reading of every paper; notes that describe introductions loosely were excluded, which
may favor tidier introductions. The gap-before-response regularity partly reflects the scheme:
a response introduced first and problematized later (P44) has no G at all. One analyst coded
every paper.

**Use.** [sections.md](../skills/hci-academic-writing/references/sections.md) now states the two
regularities and the contribution-dependent preview in general terms, without turning them
into a sequence to follow.

---

## 5e. AI-to-AI Inter-Coder Reliability (Cohen's κ) Across Spines, Flows and Introductions

Because `spines.json`, `flows.json` and `intro-moves.json` were originally produced by a single AI
coder (Claude Opus 5.5), an independent blind second AI coder (Gemini 4 Carbon High) re-coded the
raw `S01–S20` maps (with generated `Flow at a glance` blocks stripped) and all 128 `P01–P135`
analysis notes without reading any of the three existing JSON files
([second-coder.json](structure-maps/second-coder.json);
[analyze_intercoder_reliability.py](../scripts/analyze_intercoder_reliability.py) →
[intercoder-reliability.json](measurements/intercoder-reliability.json)). Existing primary codings
were not overwritten. **Epistemic boundary:** this measures codebook consistency between two AI
models, **not** human inter-rater validation.

| Layer & unit | Metric | Observed ($P_o$) | Cohen's κ (95% CI) | Substantive takeaway |
|---|---|---:|---:|---|
| **Spines** (`150` top-level sections across `S01–S20`) | 7-role multi-class κ | `96.7%` (`145/150`) | **`0.961`** (`[0.927, 0.995]`) | `20/20` identical section counts; `17/20` identical collapsed spines (mean edit dist `0.041`). 4 of 5 disagreements sit in RtD (`S02`, `S13` `A` vs `F`). Same 6 maps match `OLMFDC`; family `p = 0.369`. |
| **Flows — fixed nodes** (`106` unlabeled steps from `flows.json`) | 7-role multi-class κ | `95.3%` (`101/106`) | **`0.940`** (`[0.890, 0.991]`) | Role labels on given condensed steps are highly stable (`5` boundary disagreements: RtD `A/F`, gap `L/O`, model `A/D`). |
| **Flows — end-to-end condensation** (`20` maps × `7` roles = `140` cells) | Role-presence binary κ | `79.3%` (`111/140`) | **`0.574`** (`[0.443, 0.705]`) | Closing role agrees in `19/20` (`κ = 0.487`), but opening role diverges (`κ = 0.000`, `3/20`) because Coder 1 omitted `Opening (O)` in `17/20` 4–6 step summaries while Coder 2 included `O` in `20/20` (stripping leading `O` cuts collapsed edit distance from `0.286` to `0.158`). Confirms flows are editorial summaries. |
| **Intro moves — note inclusion** (`128` corpus notes) | Eligibility (`≥3` ordered moves) κ | `60.9%` (`78/128`) | **`0.066`** (`[-0.006, 0.138]`) | Coder 2 judged all `75/75` of Coder 1's notes eligible **plus 50 additional notes** (`125/128` total, e.g. `P01`, `P05`, `P08`, `P09`) that embed ordered moves in narrative prose. Exposes Coder 1's stricter implicit screening threshold. |
| **Intro moves — move presence** (`75` shared notes × `10` moves = `750` cells) | Pooled binary κ | `83.2%` (`624/750`) | **`0.668`** (`[0.617, 0.720]`) | Highest on explicit `Q` (`0.813`), `R` (`0.645`), `P` (`0.626`), `H` (`0.591`); opening move 10-class `κ = 0.651` (`65/75`), closing move `κ = 0.378` (`42/75`), mean sequence edit dist `0.311`. |

**Do §5d's regularities survive the second AI coder and the wider 125-note pool?** Yes, with slightly
softer bounds: gap precedes first response in **`95.3%` (`41/43`)** on the shared 75 notes and
**`93.2%` (`69/74`)** across all 125 eligible notes (vs. `100%` `38/38` in Coder 1); contribution
statements close the introduction (before optional roadmaps) in **`89.3%` (`50/56`)** and
**`91.5%` (`75/82`)** (vs. `92.1%` `35/38`); collapsed orders remain highly diverse (`73/75` and
`116/125`); and empirical papers preview method or findings roughly `37–40` percentage points more
often than systems/resource papers (`89.7%` vs. `50.0%` on `n = 75`; `85.7%` vs. `48.6%` on
`n = 125`).

---

## 6. Direct Connection to the Drafting Skill & Reproducibility

The analyses above are descriptive context for the skill; only items 1, 3, 4 and 5 below
correspond to edits made to the skill bundle in this revision, and none of the NLP outputs
has been behavior-tested as a drafting aid:

1. **Quick architecture selection without IMRaD lock-in:** [architectures.md](../skills/hci-academic-writing/references/architectures.md)
   exposes the **20-row Quick Architecture Selector** (`S01–S20`) alongside within-family
   contrasts so drafts pick dependencies matching their knowledge claim rather than imitating
   wrong-route structures.
2. **Route-specific vocabulary and claim discipline:** [routes/](../skills/hci-academic-writing/references/routes/)
   already pair route-specific commitments (e.g., mechanism/capability in `artifact` vs.
   construct harmonization in `review`) with claim-scope checks; the log-odds terms are
   broadly consistent with them but were not used to revise those files.
3. **Balanced length awareness:** [word-budgets.md](../skills/hci-academic-writing/references/word-budgets.md)
   pairs the 12 PDF-verified allocations with explicit warnings against pooling across formats.
4. **Optional pre-draft visual blueprint:** Under `Produce an actionable outline`,
   [architectures.md](../skills/hci-academic-writing/references/architectures.md) also
   lets the agent emit a compact dependency diagram (Mermaid or arrow lines inside working
   notes) mapping each planned section's knowledge output, prerequisite edges, and open
   `HCI-TODO[evidence]` gaps before prose expands.
5. **Introduction order without a template:** [sections.md](../skills/hci-academic-writing/references/sections.md)
   summarizes §5d: gap before response, contribution statement last, and previews that depend on
   the contribution, while keeping the existing adaptable sequence.
6. **Outline comparison and interactive atlas outside the skill:** [compare_outline.py](../scripts/compare_outline.py)
   reads a manuscript's `\section` and IEEE VGTC `\firstsection` headings, stops at `\appendix`,
   `\backmatter` or bibliography commands, infers O/L/M/A/F/D/C roles and lists the closest
   `S01–S20` maps with their flows and order differences. [docs/atlas.html](../docs/atlas.html)
   exposes the same matcher alongside bilingual filters across flows, spines, introductions and all
   128 notes. Both are repository tools, not part of the installed skill.
   [Validation on 56 arXiv sources](../docs/outline-validation.md): 2.5% (3/121 tuning) and
   7.0% (18/258 unseen; 6.8% with `--project-dir` on nested root `2611.39986`) of titles
   unrecognized; 38/38 roles agree with the single-analyst AI spine coding (`spines.json`) for the
   five mapped papers with sources (in-sample after error inspection).

To reproduce all numbers and figures locally (requires `.local/papers/` PDFs for PDF hash
checks; notes/JSON/SVGs/HTML verify offline):

```sh
python3 scripts/measure_single_column_sections.py --check research/measurements/single-column-sections.json
python3 scripts/analyze_corpus_nlp.py --check research/measurements/nlp-analysis.json
python3 scripts/analyze_structure_spines.py --check research/measurements/structure-spines.json
python3 scripts/analyze_evidence_usage.py --check research/measurements/evidence-usage.json
python3 scripts/assets/build_analysis_visuals.py --check
python3 scripts/analyze_intro_moves.py --check research/measurements/intro-moves.json
python3 scripts/assets/build_flow_atlas.py --check
python3 scripts/assets/build_intro_anatomy.py --check
python3 scripts/analyze_intercoder_reliability.py --check research/measurements/intercoder-reliability.json
python3 scripts/assets/build_interactive_atlas.py --check
```

---

## 7. Visual Paper-Structuring Blueprint & Conceptual System Design

![Contribution-First HCI Structuring Blueprint from Raw Evidence to Audited Outline](../assets/paper-structuring-flow-en.svg)

Turning the corpus findings (`S01–S20`, 8 route vocabularies, and guardrail motifs) into a
practical visual workflow highlights four connected stages:

1. **Evidence & claim intake:** Inventory available code, transcripts, logs, and figures;
   separate the primary knowledge contribution from method, venue label, and manuscript
   format; mark gaps explicitly as `% HCI-TODO[evidence]`.
2. **Dependency gate:** Ask what readers must grasp first before subsequent claims hold
   (grounded in the `S01–S20` dependency tables; the `dependency_first_order` keyword probe
   in §4 describes the notes, not how often source papers justify order by dependency).
3. **Conditional spine selection (`S01–S20`):** Pick or blend a starting spine matching the
   claim (e.g., capability-first `S01`, formative-first `S03`, sequential elimination
   `S15`, prose/speculative RtD `S13/S14`, comparative conceptual `S19`, harmonized method
   review `S18/S20`).
4. **Four-level planning & verification:** Co-design sections, subsection questions,
   paragraph claim–evidence units, and sentence handoffs—backed by the **Swap Test**,
   **Claim–Evidence Ledger**, and `latex_audit.py --todos`.

### Conceptual architecture for a future visual structuring tool (concept only)

If this static skill repository were later paired with an interactive authoring interface
(no runtime app is built here), the corpus infrastructure already defines three natural
building blocks:

1. **Claim & Evidence Graph Canvas:** Authors drag raw artifact/study nodes onto a canvas
   that enforces route-agnostic dependency edges (`A → B: why A before B`) and warns
   whenever an edge relies on missing material, emitting unresolved `HCI-TODO` anchors.
2. **Live Swap-Test & Reference Inspector:** Reordering blocks automatically previews how
   prerequisite dependencies break or become redundant, while displaying relevant exemplar
   contrast spines (`S01–S20`) and non-pooled 12-paper role distributions (`Protocols A–D`)
   purely as interpretive reference—never as fixed target percentages.
3. **LaTeX Round-Trip Map (`latex_audit.py` bridge):** Parsing `\section`/`\subsection`
   hierarchies, `\input` trees, `% HCI-TODO[category]` counts, and bibliography keys from
   a working project renders an up-to-date architectural diagram synced directly to `.tex`
   files.

Keeping the active deliverable as a **portable plain-text skill and reproducible static
SVG/JSON suite** preserves compatibility across Claude Code, Codex, and Antigravity with
zero web server, state-sync overhead, or premature UI lock-in.
