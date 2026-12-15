<sub>**English** · [한국어](README.ko.md)</sub>

# Hierarchical structure maps

These maps deepen selected corpus analyses. Each distinguishes actual source
organization from proposed writing guidance. A completed paper note is not
necessarily a completed map, and a map can cover selected subsections rather than
every paragraph in a manuscript. See the [active plan](../../docs/roadmap.md).

Each map opens with a generated **Flow at a glance** diagram (Mermaid, rendered on GitHub). The
condensed flows live in [flows.json](flows.json) and also feed the atlas below; regenerate both
with `python3 scripts/assets/build_flow_atlas.py`.

![Contribution flow atlas of S01–S20 grouped by structural family](../../assets/contribution-flows-en.svg)

Korean version: [contribution-flows-ko.svg](../../assets/contribution-flows-ko.svg). Heading-level
spines and their comparison: [structure-spines-en.svg](../../assets/structure-spines-en.svg).
Introduction move coding for 75 notes, including fifteen of these maps' Introduction rows, is in
[intro-moves.json](intro-moves.json) ([figure](../../assets/intro-anatomy-en.svg)). Independent
blind AI second-coder annotations (without modifying the primary files) live in
[second-coder.json](second-coder.json) ([Cohen's κ report](../analysis-report.md#5e-ai-to-ai-inter-coder-reliability-cohens-κ-across-spines-flows-and-introductions);
AI-to-AI check, not human validation). Explore flows, spines, introductions and notes interactively
in [docs/atlas.html](../../docs/atlas.html), or compare a manuscript's own outline from the CLI:
`python3 scripts/compare_outline.py path/to/main.tex`.

| Map | Contribution/form | Hierarchy | Complete local paragraph maps | Sentence maps |
|---|---|---|---|---|
| [S01 Wheeler](S01-wheeler.md) | Capability-led artifact with participatory refinement | Main sections and nested evaluation/rationale | Four ideation subsections | Two paragraphs |
| [S02 Design Bookkeeping](S02-design-bookkeeping.md) | Reflective design pictorial | Visual reading path and local headings | Conceptual page, first case, cross-cutting themes | Two case paragraphs |
| [S03 Chart4Blind](S03-chart4blind.md) | Formative-first system with two user perspectives | Nested formative/system/evaluation sequences | All formative-findings paragraphs and system opening | Two paragraphs |
| [S04 Group experiment](S04-group-experiment.md) | Experimental group-AI comparison | RQ/treatment/result/puzzle hierarchy | Two result and two discussion subsections | Two discussion paragraphs |
| [S05 Porous by Design](S05-porous-design.md) | Sociotechnical interpretation and conceptual extension | Empirical themes and question-led discussion | Both discussion subsections | Two paragraphs |
| [S06 Digital Legacy](S06-digital-legacy.md) | Interpretive review/model synthesis | Themes → model → relations → agenda | Lifecycle introduction and multi-user subsection | Two paragraphs |
| [S07 Criteria audit](S07-criteria-audit.md) | Method/instrument + audit + secondary artifact | Construction/application/tool branches | Criteria development and screening-design subsections | Two paragraphs |
| [S08 Non-design](S08-nondesign.md) | Critical/normative short argument | Questions → reframing → practice | Low/no-tech and discussion sequences | Two paragraphs |
| [S09 Turkopticon](S09-turkopticon.md) | Activist/participatory infrastructure | Stance → system arrangements → maintenance → ambivalence | Bootstrapping and maintenance subsections | Two paragraphs |
| [S10 UICrit](S10-uicrit.md) | Resource with task utility | Construction → characterization → task branches | Collection, two analyses and utility subsection | Two paragraphs |
| [S11 Genealogy](S11-genealogy.md) | Historical/sociotechnical interpretation | Eras → cross-era dimensions → implications/method | Complete nine-paragraph analytical dimension | Two paragraphs |
| [S12 Social Transparency](S12-social-transparency.md) | Concept development through design exploration | Lineage → illustrative design → interpretations → conceptual account | Complete six-paragraph design exploration | Two paragraphs |
| [S13 Mechanical Sympathy](S13-mechanical-sympathy.md) | Prose RtD articulating relational design qualities | Stance → literature → method/case → quality-by-quality extensions → horizontal grounding | Oscillations (§5.2) and horizontal grounding (§6) | Two paragraphs |
| [S14 Morse Things](S14-morse-things.md) | Material speculation with priming deployment and workshop | Stance/background → counterfactual object → priming vs. workshop → dialectical findings → philosophical discussion | `Our Study` role split and `Discussion` | Two paragraphs |
| [S15 Understanding Touch](S15-understanding-touch.md) | Multi-study sequential elimination funnel | Problem/model preview → 4 sequential steps (interviews → models → elimination → fresh evaluation) → engineering translation | Step 1 interviews and Step 4 fresh evaluation | Two paragraphs |
| [S16 Do Datasets Have Politics?](S16-dataset-politics.md) | Documentary sociotechnical analysis to value tensions | Positionality-first methods → 3-level documentary findings → 4 value trade-offs + counterexamples + recommendations | §3 Methods pipeline and §5.1 Efficiency over Care | Two paragraphs |
| [S17 Cruising Queer HCI](S17-queer-review.md) | Politically situated critical literature review | Language policy → methods/positionality → timeline → RQ2 discourse → RQ1 genres → audience-split provocations/recs | §7 Provocations and §9 Future Work | Two paragraphs |
| [S18 Fitts' Law in 3D XR](S18-fitts-review.md) | Construct-harmonizing methodological review | Equations/RW → PRISMA & harmonization rules → facet-organized distributions → comparability recs + checklist appendix | §4.3–§4.5 extraction/bias/synthesis and §6.3 recs | Two paragraphs |
| [S19 What Is Interaction?](S19-interaction.md) | Comparative multi-concept synthesis & dilemma | Definitional gap → 7 concepts (+ Table 1) → analytical jobs → Bunge determination → blind spots → constructive power & dilemma → revisit | `WHAT WORK DO THE CONCEPTS DO?` and `UNDERSTANDING LIMITS OF CONSTRUCTIVE POWER` | Two paragraphs |
| [S20 Toolkit Evaluation](S20-toolkit-evaluation.md) | Methodological taxonomy & claim-alignment review | Toolkit goals (G1–G5) → 68-paper prevalence tables → 4 identical-cadence strategies (Why/Tech/Challenges/Opps) → claim-alignment Discussion | `WHAT IS A TOOLKIT?` and `DISCUSSION` | Two paragraphs |

These twenty cases span all 11 structural families in [the structure analysis plan](../../docs/roadmap.md) and illustrate within-family and cross-family contrasts, not saturation, representativeness, or complete coverage.
No numeric section or paragraph-length sample is enlarged by these maps.

Top-level sections of all twenty maps are coded by functional role in [spines.json](spines.json); the comparison is in [analysis-report.md §5b](../analysis-report.md#5b-coded-section-spines-across-the-20-structure-maps).
