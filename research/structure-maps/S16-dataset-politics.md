# S16 — Documentary analysis scaling to sociotechnical value tensions

Source: [P16 Do Datasets Have Politics?](../analyses/P16-dataset-politics.md), CSCW 2021
Best Paper, author-hosted PACMHCI copy (37 pages, DOI `10.1145/3476058`). Re-read full
section hierarchy and inspected `pdftotext` extractions of `Introduction`, `Methods`
(pp. 7–11), `Discussion` (pp. 24–31), and `Conclusion` (pp. 31–32) on 2026-12-12;
earlier rendered inspections are recorded in P16. Locators use PACMHCI page numbers
(`1–32` main text; references `32–37`).

## 1. Actual hierarchy and dependency

| Section | Subsections in source order | Argumentative output |
|---|---|---|
| 1 Introduction, pp. 1–4 | No subsections | Societal stakes → vision dataset reliance → documentation frameworks vs. missing historical values → RQs 1–3 → 3-level Findings + 4 tensions preview |
| 2 Related Work, pp. 4–7 | `2.1 Designing for Values`; `2.2 Critiques of CV Datasets and Dataset Development Practices`; `2.3 Dataset Documentation in Machine Learning` | Connects STS/VSD value theory, targeted vision-dataset critiques, and prospective documentation checklists (`view from nowhere` gap) |
| 3 Methods, pp. 7–11 | `3.1 Researcher Positionality`; `3.2 Manuscript Corpus and Keyword List`; `3.3 Identifying Computer Vision Datasets`; `3.4 Sampling Datasets for Analysis`; `3.5 Codebook Development`; `3.6 Analysis` (`3.6.1 Structured Coding`, `3.6.2 Thematic Coding`); `3.7 Access to Research Materials` | Establishes reflexive standpoint first, transparent 50,694-to-113/114 sampling funnel, why IRR was omitted in favor of cross-checks, and open repository release |
| 4 Findings, pp. 11–23 | `4.1 Dataset Authors and their Disciplinary Practices` (4 subheadings); `4.2 Data and its Desirable Properties` (5 subheadings); `4.3 Human Actors as Annotators and Data Subjects` (3 subheadings) | Reports descriptive patterns and value language across three analytic objects: practices, data properties, and human actors |
| 5 Discussion, pp. 23–31 | Intro (pp. 23–24); `5.1 Efficiency over Care` (`5.1.1` recs); `5.2 Universality over Contextuality` (`5.2.1` recs); `5.3 Impartiality over Positionality` (`5.3.1` recs); `5.4 Model Work over Data Work` (`5.4.1` recs) | Elevates 3 empirical levels into 4 competing value trade-offs paired with counterexamples and normative interventions |
| 6 Conclusion, pp. 31–32 | No subsections | Restates value politics in technical artifacts, main tensions, and hope for reflexive curation |

Although the evidence comes from published papers and documentation, this is **not** a
literature review synthesizing external findings: papers are analyzed empirically as
cultural artifacts of disciplinary practice. Crucially, `Discussion` changes the
analytical organization completely—moving from three descriptive objects in §4 to four
normative/sociotechnical tensions in §5—instead of repeating Findings headings with
"implications" appended. Placing `3.1 Researcher Positionality` at the start of Methods
makes the interpretive lens transparent before sampling and coding choices appear.

## 2. Complete local maps: §3 Methods and §5.1 Efficiency over Care

### §3 Methods (standpoint + corpus pipeline + methodological rigor), pp. 7–11

| Subsection | Rhetorical job | Relation to previous / handoff |
|---|---|---|
| `3.1 Researcher Positionality` (p. 7) | Declares disciplinary backgrounds, employment context, and frames interpretive standpoint as reflexive strength rather than external-validity flaw | Bridges `2.3`'s critique of "view from nowhere" directly into method design |
| `3.2 Manuscript Corpus and Keyword List` (pp. 7–8) | Reduces 50,694 IEEE CV manuscripts and 247,126 keywords down to 3 task categories (Face, Body, Non-Corporeal) | Operationalizes broad computer-vision field into sampleable tasks |
| `3.3 Identifying Computer Vision Datasets` (pp. 8–9) | Samples task keywords + snowballs original dataset papers (yielding 686 total unique datasets before final draw) | Separates paper mentions from originating dataset publications |
| `3.4 Sampling Datasets for Analysis` (p. 9) | Explains purposive ImageNet inclusion (13) plus stratified random sample (100 → 113 datasets, 114 papers) and Table 1 check | Demonstrates proportional coverage across task categories |
| `3.5 Codebook Development` (p. 9) | Details iterative multi-artifact coding (papers, websites, slides) into 95 variables | Defines extraction schema across public documentation |
| `3.6.1 Structured Coding` (p. 9–10) | Explains single-primary-coder division, explicitly justifies omitting formal IRR, and reports cross-checks + Python consistency checks | Matches rigor claims to interpretive document coding rather than forcing consensus stats |
| `3.6.2 Thematic Coding` (p. 10) | Defines "value language" with an ImageNet excerpt and traces open coding → focused themes → memos | Explains how silences and explicit statements yield interpretive themes |
| `3.7 Access to Research Materials` (pp. 10–11) | Releases codebook, corpus, procedures, and analysis code on Zenodo | Makes documentary claims inspectable and hands off to §4 Findings |

### §5.1 Efficiency over Care (Discussion value tension), pp. 24–26

| Paragraph | Rhetorical job | Relation to previous / handoff |
|---|---|---|
| §5.1 ¶1 (p. 24) | Synthesizes efficiency-oriented practices from §4: sparse documentation paragraphs, cheap web scraping, privacy framed as obstacle | Recasts §4.1–4.2 descriptive counts into an overarching disciplinary value |
| §5.1 ¶2 (p. 25) | Addresses apparent counter-evidence (debiasing/QC investments) and shows they are framed as costs to minimize via cheap crowd labor | Preempts a "quality work disproves efficiency" objection |
| §5.1 ¶3 (p. 25) | Connects absent worker perspectives/sensitive-data ethics to dehumanization and rigor threats | Deepens the critique from time/cost to ethical consequences |
| §5.1 ¶4 (p. 25) | Names what efficiency silences (`care`), documents missing compensation/IRB reports, and links to gig-economy inequality | States the central value trade-off explicitly |
| §5.1 ¶5 (p. 25) | Introduces a concrete counterexample (`CAFE`) showing parental consent/IRB care alongside remaining gaps (data-use/compensation) | Prevents overclaiming exceptionless neglect while deepening criteria |
| `5.1.1` Intro + 4 bullets (pp. 25–26) | Translates the tension into concrete recommendations (rights/licensing, context-aware pay, IRB checks, repository stewardship) | Grounds normative proposals in prior social-computing/stewardship scholarship |

## 3. Sentence map — §3.1 ¶2 (`Researcher Positionality`, p. 7)

Five sentences:
1. Acknowledge that authors' perspectives shape interpretation and CV researchers may
   characterize values differently.
2. State the anticipated external-validity objection explicitly.
3. Reject that framing, arguing the standpoint is a strength rather than weakness.
4. Connect explicit positionality to reflexive acknowledgment of a social-computing
   subject position.
5. Articulate the resulting stance viewing science as both technical and social practice.

Flow: **concession of perspective → anticipated objection → reframing → reflexive
warrant → epistemological commitment**. Answering the validity critique upfront removes
the need for apologetic hedges in Findings.

## 4. Sentence map — §5.1 ¶5 (`A counterexample within our`, p. 25)

Five sentences:
1. Introduce a corpus counterexample (`CAFE`) that prioritized care.
2. Specify parental consent for collecting children's face data.
3. Specify formal IRB review, vulnerable-population status, and required harm/benefit
   accounting.
4. Concede slower/more laborious studio collection while interpreting it as mindfulness
   toward privacy and autonomy.
5. Note two care dimensions still missing in `CAFE` (downstream data-use ethics and
   subject/annotator compensation).

Flow: **counterexample claim → consent evidence → institutional oversight → warranted
interpretation → residual limitation**. S5 shows that even positive counterexamples can
be analyzed carefully rather than idealized.

## 5. Contrast and conditional transfer

Compared with S05 ([Porous by Design](S05-porous-design.md)), which uses participant
interviews to build worker-platform themes and extend a care framework, P16 studies
**public publications and websites as empirical documentary evidence** (`Situated /
sociotechnical account` family). Its Discussion reorganizes Findings across a new axis
(4 value trade-offs paired with counterexamples and institutional recommendations) rather
than mirroring §4 subsections.

Use this structure when analyzing documents, policies, or reporting practices as social
artifacts: put positionality and sampling/coding rules upfront; keep what documentation
states or omits distinct from unrecorded researcher motives; change analytical scale from
descriptive patterns in Findings to tensions/mechanisms in Discussion; and include
counterexamples before proposing institutional or practice changes.
