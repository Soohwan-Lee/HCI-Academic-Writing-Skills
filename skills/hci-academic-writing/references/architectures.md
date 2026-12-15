<sub>**English** · [한국어](architectures.ko.md)</sub>

# Choose and develop a manuscript architecture

Use for a whole-paper outline, a substantial section draft, or structural revision.
The unit of planning is **section → subsection → paragraph → sentence relation**.
Do not substitute an Introduction/Methods/Results list for an argument plan. Read
the relevant contribution route as well; these alternatives are conditional aids,
not venue templates or an exhaustive taxonomy.

![How sections shift across eight HCI contributions: opening, related work, core development, evidence and discussion, with common structural departures](figures/section-matrix-en.svg)

## Choose the spine from dependencies

Ask what must become intelligible first: a practice/problem, a new capability,
a material encounter, an intervention contrast, or a conceptual dispute. Identify
the source of design commitments and the knowledge object the manuscript delivers.
A formative study is one possible origin, not a required ceremony. Distinguish
literature-derived goals, technical constraints, participant accounts, negotiated
commitments, prior practice and retrospective interpretation.

The same venue can publish several architectures. A paper containing a system,
interviews and an evaluation can still be primarily empirical, conceptual or design
research. Find the contribution's argument before arranging the activities.

## Source-grounded structural alternatives

### Quick architecture selector (conditional aids, not venue templates)

Select a candidate spine by what becomes intelligible first, then adapt to the project's evidence:

| Structural family | Knowledge claim / manuscript situation | Contrasting source spines | Primary structural separation |
|---|---|---|---|
| **Artifact / capability** | Novel interaction capability refined through workshops | **S01** [P125 Wheeler](https://doi.org/10.1145/3654777.3676396) | Modes overview → rationale → implementation → capability-specific evals |
| **Artifact / capability** | Need-driven system uniting creator & recipient roles | **S03** [P134 Chart4Blind](https://doi.org/10.1145/3640543.3645175) | Nested formative inquiry → design translation → dual-perspective eval |
| **Empirical (quant / multi-study)** | Randomized condition contrast + mechanism puzzle | **S04** [P103 Devil's Advocate](https://doi.org/10.1145/3640543.3645199) | RQ-led design → treatment/process results → outcome-puzzle Discussion |
| **Empirical + Artifact hybrid** | Sequential elimination isolating root cause before fix | **S15** [P55 Understanding Touch](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/analyses/P55-understanding-touch.md) ([S15 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S15-understanding-touch.md)) | Model preview → diagnostic steps (`1..N`) eliminating hypotheses → re-evaluated model |
| **Situated / sociotechnical** | Relational interview study extending a lens | **S05** [P129 Porous by Design](https://doi.org/10.1145/3643834.3661552) | Relationship-grouped findings → relational lens & responsibility Discussion |
| **Situated / documentary** | Content/archival audit surfacing epistemic values | **S16** [P16 Dataset Politics](https://doi.org/10.1145/3476058) ([S16 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S16-dataset-politics.md)) | Positionality-first documentary methods → multi-level findings → value tensions |
| **Design / RtD (visual)** | Visual-argument portfolio with cross-case themes | **S02** [P128 Design Bookkeeping](https://doi.org/10.1145/3643834.3660754) | Context → lens → uniform visual cases → cross-case cultivation |
| **Design / RtD (prose concept)** | First-person craft case articulating relational qualities | **S13** [P43 Mechanical Sympathy](https://doi.org/10.1145/3643834.3661514) ([S13 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S13-mechanical-sympathy.md)) | Design case → articulated qualities & extensions → horizontal cross-case grounding |
| **Design / RtD (speculative)** | Speculative deployment + workshop probing ambiguity | **S14** [P44 Morse Things](https://doi.org/10.1145/3064663.3064734) ([S14 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S14-morse-things.md)) | Counterfactual artifact → priming-vs.-workshop split → dialectical themes → philosophy |
| **Participatory / action** | Infrastructure deployed with ongoing labor & tension | **S09** [P112 Turkopticon](https://doi.org/10.1145/2470654.2470742) | Institutional stance → social/technical arrangements → maintenance & ambivalence |
| **Conceptual / theoretical** | One novel lens illustrated through scenario design | **S12** [P119 Social Transparency](https://doi.org/10.1145/3411764.3445188) | Lineage → illustrative design → interpreted contexts → conceptual account |
| **Conceptual / comparative** | Competing implicit theories audited on one footing | **S19** [P68 Interaction](https://doi.org/10.1145/3025453.3025765) ([S19 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S19-interaction.md)) | Definitional gap → comparative table/catalog → utility → neutral meta-lens → dilemma |
| **Critical / normative** | Concise position essay challenging solutionism | **S08** [P111 Non-design](https://doi.org/10.1145/1978942.1979275) | Escalating critical cases → reframed research stance → practice implications |
| **Historical / genealogical** | Multi-decade corpus traced across continuity/shift | **S11** [P115 Genealogy](https://doi.org/10.1145/3788066) | Chronological eras → cross-era analytical dimensions (at a separate level) |
| **Method / measurement** | New reporting instrument + empirical audit + tool | **S07** [P121 Criteria Audit](https://doi.org/10.1145/3544548.3580848) | Statistical/method gap → criteria design → manual audit → separate tool branch |
| **Method / taxonomy** | Survey of field evaluation practices & alignment rule | **S20** [P12 Toolkit Evaluation](https://doi.org/10.1145/3173574.3173610) ([S20 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S20-toolkit-evaluation.md)) | Domain goals → prevalence table → invariant 4-beat categories → removal test |
| **Resource / benchmark** | Curated dataset with multiple downstream tasks | **S10** [P132 UICrit](https://doi.org/10.1145/3654777.3676381) | Provenance & schema → characterization & external comparison → task utility branches |
| **Literature synthesis (model)** | Qualitative themes synthesized into a lifecycle model | **S06** [P123 Digital Legacy](https://doi.org/10.1145/3610059) | Thematic map → relational lifecycle model → multi-actor/temporal interrogation → agenda |
| **Literature synthesis (critical)** | Politically situated corpus audit by genre & framing | **S17** [P122 Queer HCI](https://doi.org/10.1145/3613904.3642494) ([S17 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S17-queer-review.md)) | Language/positionality stance → timeline → peripheral discourse → focal genres → provocations |
| **Literature synthesis (method)** | Equation-led harmonization & checklist synthesis | **S18** [P62 Fitts' XR Review](https://doi.org/10.1145/3706598.3713623) ([S18 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S18-fitts-review.md)) | Formal equations → PRISMA & merge/exclude rules → facet distributions → checklist |

### Capability first, rationale second

[P125 Wheeler](https://doi.org/10.1145/3654777.3676396), author PDF §§3–6,
introduces interaction modes, explains ideation/refinement, then describes layered
implementation and capability-specific evaluations. Its initial mapping draws on
prior work; participatory sessions refine embodiments. It has no obligatory
standalone Design Goals section.

A working outline can develop:

- **Overview:** user-visible modes → worked action → boundary case → mode switching.
- **Rationale:** problem/action cost → inherited mechanism and difference → physical
  constraint and rejected alternative → participatory embodiment choices → iterations.
- **Implementation:** components in their explanatory dependency order.
- **Evaluation:** shared setup once → capability-specific tasks/procedures → measured
  outcomes → experience/failure analysis → distinct situated-use evidence if available.

Within rationale, a paragraph can compare alternatives, locate an unresolved bodily
constraint, introduce a combined design and explain why another option conflicts
with the interaction. It should deliver a decision, not a chronological list of
prototypes. Use this spine when readers need to see the capability before its
rationale makes sense.

### Formative inquiry first, then design translation

[P134 Chart4Blind](https://doi.org/10.1145/3640543.3645175), arXiv v2 §§3–6,
contains a nested formative method/findings sequence, design principles, system
modules/interface, creator usability study and recipient output exploration.

A working outline can develop:

- **Formative inquiry:** scope/participants → actual elicitation and analysis →
  findings grouped by consequential work → design translation.
- **Design commitments:** trace each goal to its source; distinguish a finding from
  the authors' chosen response. Do not invent an interview to justify a known goal.
- **System:** end-to-end walkthrough → modules → interactions that enact goals.
- **Evaluation:** separate perspectives or claims where they need different tasks
  and evidence; do not merge creators and recipients into an unspecified “user.”

A finding subsection can use paragraph 1 to compare existing workflows and locate
burden; paragraph 2 to identify common steps, obstacles and the chosen requirement.
A following subsection can narrow to costly operations, then another to output needs.
This is one useful scale progression, not a required three-subsection structure.

### Reflective cases and visual argument

[P128 Design Bookkeeping](https://doi.org/10.1145/3643834.3660754), PDF pp.2–12,
uses finished work/context → reflective lens → six visual cases → cross-case
interpretation → possible cultivation/circulation. Each case identifies material,
explains emergence and interprets what it makes intelligible.

A working case page can contain a knowledge-oriented title, an object descriptor,
an origin paragraph, an interpretive paragraph and a connected visual sequence.
The origin paragraph explains the material problem and response. The interpretation
paragraph explains what the encounter changes in understanding. Caption/image
relationships can carry a transformation that prose alone does not show.

Cross-case discussion should change scale: relation among cases → dimensions of
that relation → audience/transfer conditions → possible use. Do not replace this
with a generic effectiveness evaluation. Other RtD forms need other spines; a
longitudinal deployment or speculative encounter may turn on time and relationships
rather than a repeated case-page format.

### Intervention comparison with explanatory follow-up

[P103 Devil's Advocate](https://doi.org/10.1145/3640543.3645199), PDF §§3–5,
places RQs inside Study Design, followed by task, treatments, procedure and measures.
Results move through comparison questions and then exploratory conversation analysis.
Discussion develops outcome puzzles and implications.

A working outline can develop:

- **Study design:** questions → task → manipulated conditions → procedure → measures
  and units. Explain implemented conditions where needed to understand the contrast.
- **Results:** primary contrast → factors/conditional contrasts → different outcome
  perspectives → exploratory material, if that is the actual design.
- **Discussion:** central answer and possible explanation → boundary/puzzle →
  competing interpretations → design/research consequence.

For group research, group decisions, individual perceptions and conversation traces
may meet in a discussion paragraph but remain distinct evidence. A six-sentence
puzzle paragraph can establish contrasting outcomes, propose an explanation, explain
its relevance, derive a tension and motivate inquiry. Do not copy the sentence
count; preserve the dependency that makes the interpretation understandable.

### Situated relations and conceptual extension

[P129 Porous by Design](https://doi.org/10.1145/3643834.3661552), author PDF
§§4–5, organizes findings by personhood, safety and isolation; discussion asks about
porosity and worker-centered design. Interview material has an independent social
and conceptual contribution, not merely a role in requirements gathering.

For the findings body, group subsections by the relationship each explains;
P129 moves from personhood to safety and isolation, nesting more specific tensions
under the latter two. Within a subsection, connect situated material to the
relationship rather than treating each interview question as a heading. This is
a proposed transfer of its organization, not a required set of themes.

A working discussion can develop paragraph 1 around the observed relation and its
empirical referents; paragraph 2 around conceptual lineage, difference and a concrete
example; paragraph 3 around its implications for responsibility. Another subsection
may proceed benefit → unequal costs/complication → qualified direction. Keep the
complication next to the direction it changes, rather than bury it in generic limits.

A normative or conceptual endpoint does not require a future prototype to become a
contribution. Use the qualitative and sociotechnical guides for other forms; this
example is not a universal theme-count or interview-paper structure.

### Literature map, then conceptual synthesis

[P123 Digital Legacy](https://doi.org/10.1145/3610059), author PDF pp.7–23,
separates thematic findings from a lifecycle interpretation, then develops
interdependencies, multiple actors, generations and an agenda. It does not repeat
the analyzed corpus in a standalone Related Work section.

A synthesis subsection can move through observed relationships → conceptual
analogy/ancestry → examples across papers → departure from the antecedent model
→ consolidated model and intended use. A subsequent subsection should exercise
the model: identify an overly simple reading, supply different relational cases,
consider an awkward boundary case, then motivate a question. Do not confuse the
number of coded themes with the dimensions or stages of the conceptual output.
Other review forms need other spines; use the review route to distinguish mapping,
critical interpretation and effect synthesis.

### Instrument construction, application, then a secondary artifact

[P121 Research Ethics/Openness/Transparency](https://doi.org/10.1145/3544548.3580848)
places criteria construction before the audit method/results, then adds a screening
prototype with its own rationale, implementation and evaluation. The prototype did
not generate the manually coded audit findings.

For a method contribution, a construction subsection can explain origins/refinement,
version/applicability, then rationale and reuse. An application subsection answers a
different question: how the instrument was applied to a sample. If automation is a
secondary branch, distinguish the envisioned human workflow from the implemented
component before reporting its evidence. Design considerations can be derived from
heterogeneous tasks and error costs without a fabricated formative study.

### Critical questions, reframing and practice

[P111 Non-design](https://doi.org/10.1145/1978942.1979275), a four-page author
manuscript, progresses through questions about alternatives, harms and computational
problem transformations. Discussion interprets this progression and challenges the
problem–solution premise; the ending gives implications for research practice.

A critical-case subsection can start with an evaluative question and familiar
contrast, develop one case, then use another to change the analytical scale and
prepare the next question. Discussion may need positioning → distinction →
concession/counterargument → reframing rather than a results recap. Keep the
premises and case reasoning inspectable. Do not invent a Methods section, empirical
validation or a final prototype when the contribution is a defensible position.

### Intervention, infrastructure and maintenance

[P112 Turkopticon](https://doi.org/10.1145/2470654.2470742) develops stance and
institutional context before motivation and system arrangements; discussion turns
to maintenance, strategic quantification, publics and ambivalent success.

The core body can move from stakeholder concerns to the arrangements that enact
a response: reputation, initial participation, retaliation and moderation in this
case. A local sequence can connect a concern, the arrangement, participation in
practice and the resulting tension; maintenance then revisits who sustains it.
This conditional plan differs from a component-by-component implementation report.

An infrastructure subsection can explain the coordination problem, the initial
arrangement, what participation exposed, and the adjustment or unresolved cost.
A maintenance subsection can move from concrete support work to dependencies and
then to what sustaining the intervention means. Keep technical choices connected
to who must do the work. A generic usability study cannot replace this argument;
participation alone also does not establish community control.

### Resource construction and differentiated utility

[P132 UICrit](https://doi.org/10.1145/3654777.3676381) (UIST 2024; author PDF) separates collection, dataset
characterization and applications with nested task-specific methods/results.

A construction closing paragraph can deliver effort → resulting records → schema
→ examples → analysis handoff. Characterization subsections can use analytical
procedure → categories/distribution → comparison to an external space → coverage
interpretation. Utility branches then explain the task, configuration and evidence.
Do not collapse resource coverage, task performance and prospective reuse into one
claim. For benchmarks or repositories, adapt the utility branch to their actual use.

### Historical sequence followed by cross-period interpretation

[P115](https://doi.org/10.1145/3788066)'s sociotechnical genealogy (CSCW 2026; arXiv v1) separates
four eras from three cross-era analytical dimensions. Historical sections establish
changes that later interpretive subsections can connect.

Within each period, establish the relevant configuration, practices and documented
change needed for later comparison. Select cross-period dimensions because they
explain continuity or transformation across those accounts. Keep chronological
headings and analytical dimensions at different levels instead of repeating eras
as discussion subsections. This is editorial guidance derived from the mapped order.

A dimension subsection can begin with an inherited framing, examine a documented
case, state the interpretive shift, and develop its temporal, relational or
institutional implications. Readers need the case before its conceptual consequence.
A chronological narrative alone does not perform the cross-period synthesis;
repeating each era in discussion also leaves the interpretive work undone. Keep
historical actors' accounts, documentary evidence and the authors' judgments legible.

### Concept development through an illustrative design

[P119 Social Transparency](https://doi.org/10.1145/3411764.3445188), arXiv v1
§§2–6, develops conceptual lineage, scenario-based design exploration, interview
methods, interpreted contexts and theoretical discussion.

The exploration section can progress through concept scope → why this material
supports inquiry → how its elements emerged → relationship to prior concepts →
audience/scenario choice → consequential encounter details. In P119, the findings first establish the limits of technical explanation, then
develop three contextual levels, examine the four design elements, and consider
transfer and challenges. A transferable plan is motivating inadequacy → conceptual
dimensions → what the representation reveals → transfer/boundaries. For each
dimension, a working paragraph sequence can locate the interpretive question,
examine situated material and state what changes in the concept. Discussion then
connects these changes to the broader account of explainability. This paragraph
plan is an editorial proposal; the observed section order is source-specific. Unlike a formative-first
system paper, the illustrative design supports conceptual development; interviews
need not become either requirements or an effectiveness test.

### Relational design qualities and horizontal grounding

[P43 Mechanical Sympathy](https://doi.org/10.1145/3643834.3661514) (DIS 2024 Best Paper;
[S13 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S13-mechanical-sympathy.md))
uses first-person Research through Design without a Results–Discussion split: Stance &
literature → Method → Design Case (`How to Train Your Drone`) → `Articulating the Qualities`
→ `Grounding Horizontally` → Conclusion.

A working outline can build the Design Case around sensory engagement and field-note traces,
then devote one subsection per proposed quality where lived encounters alternate with
derived conceptual extensions (`E1..E5`). Close with horizontal grounding across adjacent
RtD artifacts and design domains rather than claiming post-hoc generalizability. Do not
force this prose RtD organization into a summative usability evaluation or a portfolio-style
visual case grid (`S02`).

### Material speculation with a role-split study

[P44 Morse Things](https://doi.org/10.1145/3064663.3064734) (DIS 2017;
[S14 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S14-morse-things.md))
organizes speculative design around counterfactual framing → artifact/system account →
explicitly split study phases (home deployment for priming/defamiliarization; group
workshop for shared reflection) → dialectical findings (`Searching for Humanness`, `Things
for Themselves`, `In-Between`) → philosophical Discussion → Call for Future Research.

Keep the causal roles of multi-stage deployments distinct in Methods and Findings so open
deployment works as sensory priming while group workshops elicit reflective ambiguity. Do
not flatten dialectical tensions (*humanness vs. thing-centeredness*) into tidy usability
wins, and avoid fabricating design requirements out of speculative encounters.

### Sequential hypothesis elimination across studies

[P55 Understanding Touch](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/analyses/P55-understanding-touch.md)
(CHI 2011; [S15 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S15-understanding-touch.md))
chains qualitative interviews and quantitative apparatus experiments as a cumulative
diagnostic funnel (`Steps 1–4`): problem & early preview → user error interviews (`Step 1`)
→ competing mental/optical models (`Step 2`) → sequential elimination isolating root cause
(`Step 3`) → fresh-apparatus validation (`Step 4`) → engineering translation.

Each step's design must depend visibly on what the previous step eliminated or left
ambiguous. Prefer a sequential funnel when a single omnibus experiment would leave
mechanisms confounded; use `S04` (`P103`) instead for one randomized contrast with post-hoc
process checks, and reserve mixed-methods designs where qualitative and quantitative
strands run independently for explicit convergence/divergence synthesis.

### Documentary inspection leading to value tensions

[P16 Do Datasets Have Politics?](https://doi.org/10.1145/3476058) (CSCW 2021;
[S16 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S16-dataset-politics.md))
inspects dataset documentation with positionality and sampling upfront (`§3`), multi-level
textual findings (`§4`), value-tension trade-offs (`§5` pairing dominant values with
counterexamples), and concrete practice recommendations (`§6`).

Place positionality, institutional scope, and systematic exclusion rules ahead of findings,
structure documentary evidence from document-level anatomy to cross-corpus themes, and
frame normative discussion as competing institutional values illustrated with non-dominant
counterexamples rather than undifferentiated deficit lists. Contrast with `S05` (`P129`)
for interview-based relational fieldwork.

### Politically situated critical literature review

[P122 Cruising Queer HCI](https://doi.org/10.1145/3613904.3642494) (CHI 2024;
[S17 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S17-queer-review.md))
omits a standalone Related Work section in favor of an upfront language/citation-policy
statement (`§2`) and positionality-grounded corpus methods (`§3`), before separating timeline
trends (`§4`), peripheral versus substantive research (`§5`, RQ2), and interpretive genre
critiques (`§6`, RQ1), ending with audience-split provocations (`§7`, `§9`).

Put terminological policy before screening when keyword inclusion carries political or
definitional stakes, separate superficial corpus mentions from substantive engagement
into different findings sections, and divide implications clearly across practitioner and
reviewing communities. Unlike `S06` (`P123`), this spine delivers critical historiography
rather than an operational lifecycle model.

### Construct-harmonizing methodological review

[P62 Fitts' Law in 3D XR](https://doi.org/10.1145/3706598.3713623) (CHI 2025;
[S18 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S18-fitts-review.md))
frontloads mathematical equations (`§2`) and corpus growth objectives (`§3`) so readers can
follow PRISMA screening (`1,957 → 119 papers / 122 studies`), explicit semantic merge and
exclusion rules (`§4.3`), and self-critiqued risk of bias (`§4.4–§4.5`) before facet-by-facet
distributions (`§5`), comparability diagnosis (`§6.3`), and runnable checklists (`Appendix B`).

Place construct definitions upfront whenever variable names diverge across primary studies,
keep article counts distinct from study/experiment counts, report plot-digitization precision
limits and partial study weights openly, and distinguish observed modal practice from
validated experimental optimality. Contrast with `S06` (`P123`) and `S17` (`P122`).

### Comparative multi-concept synthesis and dilemma

[P68 What Is Interaction?](https://doi.org/10.1145/3025453.3025765) (CHI 2017;
[S19 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S19-interaction.md))
recovers seven latent theories of interaction using an upfront unified matrix (`Table 1`),
shifts to pragmatic scholarly uses (`WHAT WORK DO THE CONCEPTS DO?`), introduces a neutral
determination metalanguage (`Bunge`), diagnoses shared blind spots, and formalizes a
fundamental trade-off (`Constructive Power`: broad sensitizing scope vs. narrow local
determinacy).

When comparing rival theoretical traditions, install the unifying facet grid early, establish
what each tradition makes tractable *before* auditing its blind spots, supply an independent
analytical yardstick, and place formal definitions *after* worked intuitive anchors (`S19 §4`).
Contrast with `S12` (`P119`) when advancing a single conceptual framework rather than
reconciling plural traditions.

### Methodological taxonomy and claim-alignment review

[P12 Toolkit Evaluation](https://doi.org/10.1145/3173574.3173610) (CHI 2018;
[S20 map](https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills/blob/main/research/structure-maps/S20-toolkit-evaluation.md))
defines domain contribution goals (`G1–G5`) before presenting a 68-paper prevalence grid
(`Table 1–2`), walks through four evaluation strategies using an invariant 4-beat subsection
rhythm (`Why → Techniques → Challenges → Reflection and Opportunities`), and pivots in
Discussion to claim–method alignment (`Rethinking Evaluation`'s counterfactual removal test).

Frontload contribution goals so readers evaluate methods against claims rather than habit,
repeat identical subheadings across taxonomy categories to enable horizontal scanning,
separate demonstration legitimacy and narrow usability traps cleanly, and treat survey
prevalence as descriptive landscape rather than prescriptive proof. Contrast with `S07`
(`P121`) for single-instrument construction and statistical auditing.

## Produce an actionable outline

For a substantial outline request, provide enough detail to draft from:

1. **Section purpose and position:** what the reader learns here and why here.
2. **Subsection sequence:** the questions each answers; merge duplicated jobs.
3. **Paragraph plan:** one working claim/question and its supporting material per
   paragraph; name the logical handoff, not just “transition.”
4. **One representative sentence flow:** role sequence and referents for a difficult
   paragraph. Expand to full prose when the user asks for drafting.

Use author-supplied evidence and actual project files. Keep these planning labels in
working notes or requested outlines; do not insert them into the finished manuscript.
For a small revision, repair the relevant dependency directly without imposing a
full outline or new project artifact.

Before choosing a structure, ask what would break if two sections or paragraphs
swapped. If nothing changes and their jobs overlap, consider consolidation. If a
later claim depends on an earlier definition, case or comparison, preserve that
order or provide the necessary preview. An early system overview and a later design
rationale can both be legitimate even when research occurred in another order.

### Optional schematic blueprint (visual spine before prose)

When the author asks to map, compare, or visualize a manuscript's structure before
drafting, render a compact dependency schematic alongside the outline rather than adding
extra planning prose. A schematic should fit in one view (`flowchart LR` in Mermaid or
plain arrow lines in working notes/chat) and show four things for each planned section:

1. **Knowledge output:** what the reader learns here (never an empty `Methods` or
   `Results` shell without a claim object).
2. **Dependency edges (`A --> B`):** which definition, design constraint, or empirical
   case `A` must establish before `B` becomes intelligible.
3. **Functional role & open evidence boundaries:** label missing materials as open
   `HCI-TODO[evidence]` dependencies on the node rather than smoothing them over with
   assumed steps.
4. **Alternative swap test:** flag any node whose incoming/outgoing edges stay identical
   when reordered with its neighbor as a candidate for consolidation.

Keep schematics inside chat responses or working notes (`ARCHITECTURE-PLAN.md` or
Markdown scratch); never insert planning node graphs or labels into compiled `.tex`
prose.

Coverage note: these twenty source-specific contrasts (`S01–S20`) span all eleven
structural families documented in the repository, adding within-family variation across
prose RtD (`S13`, `S14`), sequential multi-study empirical chains (`S15`), documentary
sociotechnical work (`S16`), critical and methodological literature syntheses (`S17`,
`S18`), comparative conceptual essays (`S19`), and survey-driven methodological frameworks
(`S20`). Single-map families (participatory infrastructure `S09`, resource construction
`S10`) and non-sequential mixed-methods hybrids remain open for future within-family
contrast. Use the relevant route, contribution catalogue, and a verified source map when
a claim needs another organization; no optimal paragraph counts or venue-wide frequencies
have been established.
