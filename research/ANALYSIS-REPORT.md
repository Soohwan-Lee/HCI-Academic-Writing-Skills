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
- Vector figures (5 SVGs): `python3 scripts/assets/build_analysis_visuals.py`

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
[structure analysis plan](../docs/STRUCTURE-ANALYSIS-PLAN.md), leaving only participatory
infrastructure (`S09`) and resource construction (`S10`) with single deep maps plus
non-sequential mixed-methods hybrids open for future expansion.

---

## 2. Rhetorical Similarity Map Across Writing Routes

![2D Classical MDS projection and 8x8 TF-IDF cosine similarity matrix](../assets/rhetorical-map.svg)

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
  and `conceptual ↔ design` (`cos = 0.554`). By contrast, `resource` stays farthest from
  `design` (`0.312`), `review` (`0.336`), and `conceptual` (`0.353`).
- **Transparent dimensionality caveat:** Kruskal stress-1 is **`0.492`**, demonstrating that
  an 8-route space spans more than two latent dimensions (e.g., `method` bridges both
  statistical experimentation and RtD/toolkit framing: `0.531` with `conceptual`, `0.502`
  with `artifact`). Always read the 2D MDS scatter together with the exact `8×8` cosine matrix.

---

## 3. Distinctive Vocabulary Signatures (Monroe Log-Odds)

![Monroe Informative Dirichlet Log-Odds distinctive terms across 8 routes](../assets/route-distinctive-terms.svg)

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

Explicit regex probes across cleaned non-provenance sections show **where analytical rigor
concentrates — and where our own notes reveal uneven emphasis** (`mean = 3.24` matched
motifs per note):

| Guardrail motif | Notes matching | Artifact | Qual | Quant | Concept | Review | Design | Method | Resource |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Claim–evidence–warrant calibration** | **119 (93.0%)** | 90% | 96% | 83% | 100% | 100% | 91% | 89% | 100% |
| **Paragraph / sentence handoff** | **78 (60.9%)** | 73% | 44% | 50% | 77% | 75% | 55% | 44% | 67% |
| **Reader-dependency section order** | **57 (44.5%)** | 60% | 32% | 50% | 47% | 17% | 46% | 33% | 67% |
| **Positionality, power & ethics check** | **49 (38.3%)** | **3%** | **72%** | **17%** | 53% | 58% | 55% | 33% | 33% |
| **Negative case & tension disclosure** | **34 (26.6%)** | 27% | 32% | 17% | 29% | 0% | 46% | 22% | 50% |
| **Anti-ceremony (formative / usability)** | **27 (21.1%)** | 17% | 24% | 6% | 18% | 33% | 27% | **56%** | 0% |
| **Source-version / sample scope bound** | **26 (20.3%)** | 7% | 56% | 11% | 12% | 17% | 27% | 0% | 17% |
| **Non-prescription / anti-recipe guard** | **25 (19.5%)** | 7% | 24% | 11% | 35% | 33% | 18% | 11% | 33% |

**Self-critical finding from motif analysis:** While claim–evidence calibration reaches
`93.0%` across every route, **positionality, power & ethics reflexivity appears in `72.0%`
of qualitative notes but only `3.3%` of artifact notes (1/30) and `16.7%` of quantitative
notes (3/18)**. This measures the notes, not the source papers: the regex mixes reflexive
vocabulary (*positionality*, *reflexivity*) with topic words common in CSCW subject matter
(*institutional*, *harm*, *accountability*, *consent*), and `positionality|reflexiv*` alone
matches 0/30 artifact and 0/18 quantitative notes versus 8/25 qualitative notes. Read it as
a gap in how this archive's notes were coded — systems and experimental notes rarely record
deployment harm or stakeholder asymmetry — and a reminder reinforced by
[`sociotechnical.md`](../skills/hci-academic-writing/references/sociotechnical.md) and
[`contribution-catalogue.md`](../skills/hci-academic-writing/references/contribution-catalogue.md).

---

## 5. Internal Section Allocation Profiles Across 12 Measured Papers

![Normalized 6-role body allocations across 12 measured papers grouped by protocol](../assets/section-profiles.svg)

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

## 6. Direct Connection to the Drafting Skill & Reproducibility

The analyses above are descriptive context for the skill; only items 1, 3 and 4 below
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

To reproduce all numbers and figures locally (requires `.local/papers/` PDFs for PDF hash
checks; notes/JSON/SVGs verify offline):

```sh
python3 scripts/measure_single_column_sections.py --check research/measurements/single-column-sections.json
python3 scripts/analyze_corpus_nlp.py --check research/measurements/nlp-analysis.json
python3 scripts/assets/build_analysis_visuals.py --check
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
   (the `dependency_first_order` keyword probe matches 44.5% of notes, but 21 of those 57
   matches come only from generic phrases such as *before the*; it is not evidence of how
   often source papers justify order by dependency).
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
