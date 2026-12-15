<sub>**English** · [한국어](review-log.ko.md)</sub>

# Review log

## Gate 1 — protocol (2026-10-30)
Initial protocol committed as d5e94db. Claude Code was authenticated through
`claude.ai` (Pro), with API/provider overrides removed from the child environment.
A tool-free critique completed; runtime reported `claude-opus-5-5`. This is
advisory model review, not human inter-rater validation. Raw CLI output stays local.

Accepted revisions before corpus synthesis:
- Separate knowledge-object labels from methodological writing routes.
- Treat artifact evaluation as warrant unless it supports an independent claim.
- Retain author-stated claims separately from analyst-assigned labels in notes.
- Treat conceptual arguments and design knowledge as first-class outcomes.
- Avoid claims of route-level frequency from 1–2 exemplars.
- Use self-contained skill references and contribution-specific precedence.
- Add paragraph and sentence-level flow coding following user clarification.

Not adopted as a v1 claim: randomized sampling, matched award/non-award pairs,
representative statistics, comprehensive coverage or independent human coding.
These require a larger study. The purposive selection is documented as such.

Zotero: app launched; API status successful (Zotero 9.0.4). Item queries timed
out (helper timeout and a 45-second direct read). No library items were exported
or modified. Public full texts are used for this release; no claim of Zotero-based
personalization is made. Awards were checked independently of PDF availability.

## Gate 2 — corpus
Ten full texts obtained and PDF signatures checked; SHA-256 recorded. All five
venues represented. Six award labels have explicit evidence levels (four directly
read conference lists, one ACM certificate index corroborated by lab, one author
institution). No unverified paper is labeled non-awarded. Version differences,
selection bias, missing contribution types and Zotero timeout are recorded.
Gate outcome: suitable for exploratory exemplars, unsuitable for HCI-wide norms.

## Gate 3 — analysis and measurement
Ten full-text notes reviewed for structure, claim/evidence distinctions and a
selected sentence-by-sentence paragraph example each. Separate analysts produced
three batches; this is division of work, not independent double-coding or IRR.
Corrected P01's evaluation label to warrant; clarified P05's design knowledge vs
RtD method. P06 explicitly uses the revised 2021 arXiv version of a 2020 paper.
Two PDFs have reproducible extraction estimates and eight visual-checked prose
paragraphs. Column-order problems in other PDFs are documented, not hidden by
averaging. The short P03 bridge and P07's inductive paragraph contradict a uniform
length or always-deductive requirement. Gate outcome: proceed with examples and
clearly labeled heuristics; no statistical norms claimed.

## Workflow consultation — scope refinement
Second tool-free Claude consultation completed via verified claude.ai Pro;
runtime claude-opus-5-5, CLI 2.1.312. Prioritize claim alignment, finding-to-
implication warrants, reviewer response, scope-controlled editing, compression,
and citation-support checks. Keep one discoverable entrypoint and load routes on
demand; do not make researchers complete a taxonomy quiz before getting help.

Accepted: build-if-available, citation-movement review, no ungrounded numerical
or quoted additions, minimal diffs, scope-aware context, concrete fixture tests.
Modified: no automatic approval gate for every deletion, no mandatory claim-lock
file, and no invariant that forbids authorized label/citation changes. Preserve
existing claims by default, but let the user request substantive revisions. Static
checks are limited evidence, not a substitute for a successful build. Corpus and
coverage remain transparent in project docs even if normal editing responses stay
brief. A small optional state note is appropriate for sustained drafting, not a
mandatory new artifact for every paragraph edit.

## Expansion gate A — six papers
Parent reviewed all six notes P12–P17 and matched metadata, local PDF hashes and
analysis paths. Integrated 16 total. Retained method vs artifact distinctions,
Rico's bounded coverage and maintenance claim, the embodied narrative exception
to compulsory topic-first paragraphs, documentation vs actual practice in P16,
and scenario vs observed use in ProtoAI. These are reviewed interpretations, not
independent recoding or human validation. Toolkit/RtD papers are calibration
sources; their publication does not establish universal methodological standards.

## Expansion gate B — six system papers
Parent reviewed P18–P23, checked metadata, local hashes and unique identities;
22 papers integrated. Main safeguards: VizWiz response correctness differs from
task success; LightSpace attendance is not study N; Sauron participants did not
operate the complete plugin; Printed Optics includes manual/substituted parts;
OmniTouch error supports interface-size constraints; WirePrint's intermediate
control separates material reduction from path changes. Their varied architectures
are retained rather than normalized into IMRaD. No award inferred from reputation.

## Expansion gate C — six social/interpretive papers
Parent reviewed P30–34/P36; hashes, analysis paths and identities checked. Retained
distinctions between applying a framework and contributing one (P36 vs P30),
method as a separate contribution when explicitly defended (P34), and participant
aspirations vs critical interpretation (P33). P31's historical reanalysis is not
present-day practice; P32's care preferences are not population-wide cultural rules.
P35's anonymous draft was excluded pending an accessible replacement, not silently
treated as the final award paper. Integrated total 28; no independent double coding.

## Expansion gate D — design and conceptual synthesis
Parent reviewed P42–47, checked unique identities, hashes and notes; 34 integrated.
Preserved construction vs deployment evidence in Photobox; retrospective rather
than intended qualities in Mechanical Sympathy; expert co-speculation and priming
boundaries in Morse Things; contextual confounds in Undertable; purposive portfolio
vs systematic review in P46; missing historical voices and manuscript version in
Core Memory. P46 remains conceptual/methodological synthesis, not relabeled to fill
a design quota. Five design cases substantially widen the non-AI sample.

## Expansion gate E — input, attention and method contrasts
Root read P54–58 fully, checked two micro passages per paper against rendered
pages, and self-reviewed notes against the text. Hashes and unique IDs/DOIs pass.
Retained speed–stress trade-offs, candidate-model generation vs validation,
model fit vs performance advantage, elicitation agreement vs tested usability,
and methodological utility vs mathematical proof. P57 is coded from its actual
empirical/vocabulary claims, not as inventing elicitation. Four-page P54/P58 are
explicitly excluded from long-paper allocation models. Historical statistical
practices are not current recommendations. Crossref title search returned an
unrelated Beam Cursor record; rejected it and used an institutional bibliography
for Bubble Cursor identity instead. Integrated total 39.

## Expansion gate F — intelligent interfaces and reusable resources
Parent reviewed P24–29, hashes/paths/unique identity checked; 45 integrated. SUPPLE's
optimality is relative to its model; UI X-Ray detection and historical effort are
not randomized productivity estimates; BINGO retains the unsupported exploration
hypothesis. Webzeitgeist scale is not representativeness; WebUI attributes gains
separately to architecture and pretraining; Prefab application demonstrations do
not inherit user benefits from earlier technique studies. Retained the late and
distributed related-work alternatives and P25's promotional language as a negative
example rather than imitating every feature of an award paper.

## Expansion gate G — further empirical and design breadth
Parent reviewed P35/P37–41; metadata, hashes and unique identities checked.
P35 is a documented replacement for an excluded anonymous draft. Retained limits
on causal motivation claims in P37; contextual and political readings in P38;
empirically grounded design knowledge rather than novel artifact coding in P39;
participant goals rather than automatic empowerment in P40; reported teaching
vs observed teaching/learning in P41. No single qualitative or DIS template fits
these cases. Integrated total 51.

## Scope review — 100-paper minimum
User raised the release floor from 60 to 100 and requested persistent process
records plus separate professional English/Korean READMEs. Updated PLAN and
SAMPLING-PLAN before assigning new IDs. Existing 51 reviewed papers remain the
verified count; pending 11 and reserved 42 are not reported as completed. Route
targets total 100; labels must follow actual knowledge claims, not quotas.

## Expansion gate H — conceptual disagreement and review architectures
Parent reviewed all P48–53 analytical notes; integration checks verified source
hashes, distinct DOI/IDs and analysis paths. Integrated total 57. Retained Dourish's
objection to mandatory product implications, Bardzell's agenda vs evaluated
outcomes, and Gaver's disagreement with universal RtD criteria. P51's citation
filters bound prevalence claims; P52's overlapping categories and single-classifier
process remain explicit. P53 is historical/conceptual synthesis, not interviews
or a systematic review; manuscript title/DOI-block and numbering caveats remain.
The added paragraph measurements are pending separate replay review and are not
used to claim norms. This is parent review of original single-analyst coding, not
independent recoding or researcher validation.

## Expansion gate I — review rigor and empirical scope
Root completed P60–64 with two rendered paragraph micro analyses per paper;
identity, local source hashes and uniqueness checked. Integrated 62. Corrected P61
award from an initial mistaken Best Paper reading to **Honorable Mention**, after
checking the enclosing heading on the official CHI 2021 list. Author-site evidence
supports P64 Honorable Mention. P63 DOI verified through Crossref.
Retained post-task trait measurement and exploratory analyses in P60, distinct
review denominators in P61/P62, descriptive rather than pooled causal synthesis
in P62, nonrandom browser assignment in P63, and observational/subsample limits
in P64. P59's attempted full-text URL returned 404; it remains excluded, not read.
Two short papers in the earlier root batch remain unsuitable as long-paper length
models. No historical analysis procedure is promoted into current methodological
requirements.

## Tool gate — read-only LaTeX audit
Parent inspected the parser and reran all nine isolated tests successfully. The
helper traverses literal project-local includes, checks bibliography/label keys
and surfaces TODOs without modifying manuscripts. Macro definitions, conditional
execution and external resources are explicitly uncertain; zero errors is not a
compile or semantic-validity claim. The implementation worker separately compiled
the valid ACM fixture with shell escape disabled, writing outputs only to ignored
.local. Fixture details and limitations are in tests/latex-audit/README.md.
The helper does not upload content, run builds or infer citation correctness.

## Expansion gate J — embodied systems and interaction infrastructure
Parent read P79–83 notes; hashes/paths/DOIs and unique IDs checked on integration.
Total 67. Preserved TapSense's eight-page analyzed version vs ten-page publisher
metadata, pooled vs held-out accuracy, inFORM informal vs formal evidence, PneUI
tested material combinations vs possibilities, Zooids scenarios vs deployment, and
ERICA breadth vs within-app coverage. None inherits user-performance benefits from
technical feasibility. Selected for specific writing/evidence contrasts, not fame.
Additional IUI work is prioritized after this deliberately UIST-heavy sub-batch.

## Expansion gate K — review warrants and conceptual constructions
Parent read P65–69 notes and checked source hashes, distinct IDs/DOIs and paths.
Total 72. Preserved selected influential vs exhaustive corpora (P65), unresolved
preprint count/date inconsistencies (P66), systematic selection vs reflexive
interpretation and reported vs actual practice (P67), purposive conceptual essay
vs systematic review (P68), and curated award-paper illustration vs representative
field evidence (P69). P68's argument-last definition and P69's concession after
rebuttal provide explicit alternatives to mandatory topic-first writing. These are
interpreted examples, not independently demonstrated reader-performance effects.

## Expansion gate L — stakeholder, diary and field evidence
Parent reviewed P93–97; hashes, identity uniqueness and analysis paths checked.
Total 77. Retained stakeholder disagreement and satisfaction/performance separation
(P93), attack-budget-dependent security/usability tradeoffs without current-policy
endorsement (P94), diary needs vs search-log coverage and source arithmetic caveat
(P95), perceived sensing errors vs classifier ground truth (P96), and network work
vs demonstrated health outcomes (P97). Historical platform settings remain bounded.
No source institution or influential status substitutes for the specific selection
rationales. Each note includes two complete rendered paragraph analyses.

## Expansion gate M — design methods, pedagogy and research agenda
Parent reviewed P70–74 and checked hashes/identities/paths. Total 82. Preserved
interpretive openness with evaluation responsibility, pedagogy's concept potential
vs fully realized experience, portfolio relations vs unperformed combined deployment,
partial experiential simulation vs becoming another person, and research agenda vs
validated intervention. P71 nomination remains distinct from an award. P74 repeated
local research-focus structures are followed by integration, a useful alternative
to disconnected literature catalogs. Four DIS papers broaden method/design coverage.

## Expansion gate N — five IUI contribution contrasts
Parent reviewed P84–88; source hashes, paths and unique identities checked. Total 87.
Retained terminology-based synthesis vs community-belief inference, feature-feedback
efficiency vs terminal accuracy, task-definition-specific screen metrics, authoring
examples vs comparative productivity, and processing-speed vs end-to-end latency.
P84/P86 version inconsistencies remain visible. P88's one-user benchmark is not
its earlier elicitation sample. Award evidence is independently recorded for
FrameKit and radar; neither award licenses copying overbroad result summaries.

## Expansion gate O — learning, uncertainty and accessibility in IUI
Parent reviewed P89–92; hashes/identities/paths pass integration. Total 91. Retained
delayed vs immediate recall and effort costs; benchmark-enabled teaching study with
mixed outcomes; R-squared change vs classification accuracy and collaborator users;
and best-performing stimulus selection vs representative accessibility performance.
P92 nonsignificant ratings remain distinct from qualitative preference accounts.
Best Paper evidence for P89/P90/P92 is recorded with its primary-source level.
The additional IUI papers span empirical, method, design and artifact claims.

## Expansion gate P — collaboration, reflection and method evolution
Parent reviewed P75–78; hashes/paths/identities checked. Total 95, including one
explicit supplementary COMPASS case, so 94 from the five requested venues. P75
observed coordination vs conceptual transfer, P76 competing conceptual readings,
P77 elicitation insight vs product endorsement, and P78 normative commitments vs
corpus frequencies remain distinct. P78 is never counted as DIS. P77 author-reported
Best Paper evidence is distinguished from independently checked conference lists.
Newer examples reinforce personal relevance without narrowing the public scope.

## Expansion gate Q — collaboration, minority participation and embodied reflection
Parent reviewed P98–102; hashes/DOIs/paths checked, readability spacing corrected
by the analysis worker. Total 100 (99 requested-venue papers plus one COMPASS
contrast). Retained whose perspectives interviews capture; collection duration vs
participant longitudinal evidence; mixed-method complementarity vs representativeness;
group behavioral proxies vs performance/equity; and designed dance-data mappings
vs emergent reflective readings. The unavailable DiMicco candidate is transparently
replaced by the full CSCW Meeting Mediator paper, not its similarly titled companion
abstract. The next four complete the planned expansion; sparse resource coverage
is receiving three additional candidates rather than quota-based relabeling.

## Skill gate — concrete Claude critique and route review
Claude Code subscription authentication was checked in a sanitized child environment
(authMethod claude.ai, Pro); the tool-free concrete review used the actual entrypoint
and seven modules. Accepted: preserve author-owned claims in wording-only edits
without source-audit friction; explicit pre-results workflow; richer sentence-level
operations; scoped loading; substantive reviewer-response guidance; measure an
existing draft before applying allocation examples. Rejected: choosing the route
solely from the abstract's final sentence; treating significance as sufficient for
causal verbs; replacing illustrative exact budgets with equally unsupported ranges.
Budgets remain labeled editorial initialization, not empirically estimated ratios.
Accepted a separate searchable corpus index as follow-on so expansion is usable.
Peer read-only route reviews added method evolution, elicitation vs endorsement,
integrative agendas, competing conceptual readings and favorable-case sampling.
Corrected an overly universal agenda sequence to permit explicit critical/normative
warrants. These are model/editor reviews, not human-user validation or quality-effect
evidence. Behavioral trials remain a separate gate. Private transcripts stay local.

## Measurement and installation gate
Parent inspected and ran the measurement replay: 26 records pass, representing 32
selected paragraphs across 14 papers plus two pilot section-count records. Token
normalizations differ between pilot and later paragraphs; no pooled normative
range is inferred. Sentence counts and paragraph completeness remain original
manual checks, not automated validation.
Parent inspected the installer and compatibility documentation and reran nine
isolated tests: all pass. No global installation was performed. Official paths
are documented separately from host discovery/runtime claims. Copies are dry-run
by default, idempotent when identical and refuse conflicting destinations.

## Expansion gate R — group AI, reflection and embodied disclosure
Parent reviewed P103–106 and checked hashes, DOI/ID uniqueness and analysis paths.
Total 104, including 103 from the requested five venues; the minimum 100 is met
without counting the supplementary COMPASS example. P103 preserves group-vs-person
units and accuracy/experience tradeoffs; P104 distinguishes intervention and
measurement windows plus rebound; P105 separates reliance, agreement and performance
under conditional hypotheses; P106 keeps embodied disclosure apart from clinical
effectiveness. Four further analyses strengthen personal relevance and methodological
breadth. Three resource supplements and expanded section measurements remain pending;
corpus-size completion does not complete behavioral or release validation.

## Expansion gate S — resource hybrids and pictorial form
Parent reviewed P107–109, checked hashes/identity/path uniqueness and integrated
107 total (105 requested-venue papers, one COMPASS and one EMNLP supplement).
Screen2Words retains task–resource–model co-primary claims; HapticCap separates
original elicited signals from generated derivatives and consensus filtering from
subjective variation; Multi-lifespan Cards preserves resource/method co-primary
knowledge and its nonlinear pictorial argument. Neither supplementary venue is
relabeled. Excluded Enrico is a four-page companion contribution, not silently
counted as a target full paper. Primary route is navigational and does not erase
hybrids; resource coverage remains smaller than artifact/empirical coverage.

## Recovery gate — manifest reconciliation
The interrupted resource batch had committed three analytical notes and the 107 count,
but its fragment used short IDs while PDF filenames used descriptive IDs. The integration
script stopped before updating the manifest; a following shell command nevertheless
committed the notes. Recovery checked actual manifest length (104), normalized the three
IDs, verified source hashes and integrated them (107). No source was counted twice.
Future gated commands must stop on failure. Added explicit primary navigation routes,
retaining original knowledge-object/method fields and hybrid interpretations.

## Gate T — expanded measurements and behavioral review
Reviewed the two additional measurement scripts, source hashes, disclosed boundary
choices and replayed all five new body/section records; the earlier 26 replay records
also pass. Totals: seven body/section examples, 32 selected paragraphs in 14 papers.
Counts remain extracted estimates, not universal budgets. Reviewed both real edited
LaTeX paragraphs against fixtures and private build logs. Named-skill file loading
succeeded; automatic catalog discovery was absent. Recorded remaining unsupported
claims in generation trials instead of claiming instruction changes solved them.

## Gate U — cross-paper synthesis and portable evidence lookup
Replaced the ten-paper pilot synthesis with source-linked contribution, opening,
positioning, paragraph and form comparisons across the expanded corpus. Added a
reproducible 107-record index and pictorial/resource-hybrid guidance. Route labels
are navigation aids; no corpus frequency or prestige effect is inferred. Resource
coverage remains small. Original source texts and transcripts remain ignored.

## Gate V — public package and bilingual documentation
Final README files have matching scope, counts, installation instructions, usage
examples and validation limits. Checked 107 manifest records and corresponding
analysis paths, eight navigation-route counts and all local Markdown file links.
Installer/auditor tests: 18 passed. Corpus index is current. Official skill-creator
validator passes using temporary `uv --with pyyaml`; the initial system-Python
attempt lacked PyYAML and made no project changes. No source PDFs, private cache,
Zotero records or transcripts are tracked. GitHub visibility confirmed PUBLIC.
Reviewed the generated cover and rendered vector logo; documented their provenance.
Added original-work MIT license and contribution guidance. Full-paper author-usage,
independent human validation and automatic host discovery remain future work.

## Gate W — official award records
User pointed to SIGCHI's official program award pages. Added a source hierarchy
and an explicit verification ledger. Seven previously unverified original-year
recognitions now have official evidence; two later IUI impact awards are stored
separately. Preserved the exact Best Student Paper category for Soylent. Recorded
four bounded negative checks without treating them as universal non-award evidence.
SIGCHI JavaScript extraction/browser availability limits are explicit; indexed
official session and award content supplied the P51 match. This is one reviewed
batch, not a claim to have audited all remaining 72 unresolved records.

## Gate X — sociotechnical exemplar and taxonomy audit
Read P110 God-Saeng in full, inspected two rendered paragraph locations and recorded
its sociotechnical interpretation separately from probe method and prospective design
implications. Two Opus 5.5 consultations exposed mixed routing axes and subtype
obligations; root corrected an overstatement about probes and rejected automatic
theory-generation requirements. See taxonomy-review.md for decisions.
Current corpus: 108. Additional full-text expansion is planned, not yet completed.

## Gate Y — contribution selection and sociotechnical writing
Added a contribution catalogue and focused guidance for analytical levels, relations,
power, source perspectives and paragraph flow. Root reviewed a concrete-draft Opus
critique against four existing paper notes, corrected exemplar placement, and
reviewed eight generation cases. Recorded factual drafting and overprescriptive
measurement failures rather than asserting full behavioral success. Installer and
auditor suites still pass all 18 tests; live discovery was not retested.

## Gate Z — first-reader bilingual README revision
Claude Opus 5.5 medium drafted both guides using the current files and explicit
108-completed/208-target constraints. Root read both complete drafts, checked
installer flags and package claims, updated the newly shipped contribution guide
links, and made request inputs task-dependent. The guides explain the project folder,
what the agent edits, supplied evidence, concrete task outcomes and host-specific
validation. Local links and synchronized counts pass. Additional analyses remain
planned, not silently included in the README count.

## Gate E01 — four source-reviewed contribution contrasts
Accepted P111 (non-design), P112 (activist infrastructure), P113 (critical/generative
making) and P115 (2026 sociotechnical genealogy). Root read all main texts and
inspected paragraph renders; Opus assisted three analyses. Resolved interleaved
abstract/column extraction in P113 and checked sentence boundaries visually. Kept
normative arguments distinct from observed effects; declined a blanket theory-
generation label for P115. Verified its Method Recognition through the official
SIGCHI program and stored dated Crossref counts with database limitations.

Corpus now 112 (110 requested-venue, two supplements); second expansion 4/100.
Three older contrasts are deliberate; following batches prioritize recent papers.
The separate 30-title recent-award queue remains unanalysed. P114 is not counted.
No new numerical length measures are claimed. Updated index, coverage and both
READMEs; private sources and collection membership remain untracked.

## Gate E02 — five recent source-reviewed contrasts
Accepted P116, P117, P118, P119 and P120 after complete main-text reading and 17
page renders. Opus 5.5 medium supplied analyses; root checked ten paragraph
sequences, identities, methods, limitations and claims. Root distinguished the
24-page OSF plant-care preprint from its proceedings publication; visually checked
its typology/model/sensor triangulation and both micro-passages. Kept qualitative
explanatory claims legitimate while bounding their causal reach. Corrected scope
around Social Transparency's formative numbers, IUI expertise contrasts and null
intervals, and EarHover's user-specific training and prototype hardware. Official
awards verified for the two award-queue entrants; four Crossref snapshots recorded,
one HTTP 429 left missing. PDFs, model envelopes and library metadata stay private.

Corpus: 117; expansion: 9/100. Updated bilingual counts, candidate statuses and
coverage; further acquisition should now diversify beyond this XAI subset. Numerical
length-study denominators remain seven papers and 32 paragraphs in 14 papers.

## Gate E02b — writing guidance and behavioral limits
Integrated E02 into quantitative, artifact, paragraph and sociotechnical modules.
A subscription Opus 5.5 medium critique exposed epistemic and structural problems;
root accepted source-perspective/reflexivity corrections, restored heading scopes,
added locators and separated prototype prospects from demonstrated compatibility.
Four synthetic writing cases preserved quantitative and system comparison limits
but exposed unnecessary negative contrasts and a conceptual-contribution hedge.
Recorded those limits and the untested final editorial repairs in the behavior report.
All 18 installer/LaTeX tests, manifest-index parity and whitespace checks passed.
A minimal HCAI item API retry still timed out; no collection distribution is claimed.
Next source batch acquired three non-AI reviews/methodological audits privately;
acquisition alone is not counted as analysis.

## E03 — five source-reviewed additions (2026-10-30)
Accepted P121–123 and P125–126 after full-main-text reading, selected PDF rendering,
and root review of Opus 5.5 medium analyses through Claude subscription auth.
Manifest: 122; expansion: 14/100; remaining: 86. The duplicate P124 candidate is
existing P15, not a new paper. English/Korean counts and generated index updated.

Review decisions: distinguish reporting from actual practice; review retrieval
records from analyzed papers; interpretive lifecycle/reaction models from measured
causal sequences; normative agendas from empirical outcomes. A two-column
REFERENCES cutoff omitted Wheeler's limitations from the Claude prompt; root
recovered the source and rejected an absence inference. Primary-paper statistical
reanalyses and unverified citation-count discrepancies were not adopted. Award
verification is independent of writing-quality assessment. All five notes retain
specific transferable paragraph moves and cautions rather than treating exemplars
as flawless templates. No private PDFs, library items or Claude transcripts added.

Next gate: review-route synthesis and bounded behavior checks. Additional corpus
acquisition continues after that gate; the 100-paper expansion is not complete.

## E03b — review writing integration
Expanded review guidance for publication reporting, primary-study findings,
scholarly framing and reviewer interpretation; added metaresearch audit guidance.
Claude Opus 5.5 medium critiqued the concrete modules against supplied source notes.
Root accepted: preserve strategic-grouping concessions; distinguish dependent
manual/tool evidence; use actual selection order; add interpretive synthesis;
attribute primary interpretations; permit consequential update reviews. Root did
not adopt unverified statistical reanalysis or require meta-ethnographic vocabulary.
PDF-page locators refer to the versions in corpus metadata, not assumed DOI copies.

Four prose probes preserved key distinctions but exposed defensive, overloaded
writing and an overly simple longitudinal-data disclaimer. Root refined instructions;
no post-refinement rerun claimed. The first generic unittest discovery found zero
tests; explicit installer and LaTeX-audit discovery then passed all 18 tests. Index
and diff checks are required before commit. No live discovery or compilation retest.

## E04 — source review and acceptance (2026-10-30)
Accepted five additions, bringing the manifest to 127 and expansion to 19/100.
Root reviewed all main texts, UICrit appendices and 33 rendered pages, including
all 12 Design Bookkeeping argument pages. All five received subscription-only
Opus 5.5 medium text critiques; root retained independent source responsibility.

Accepted distinctions: reflective practice versus tested reproducibility; a theory
lens versus a conceptual extension; worker accounts versus algorithm internals;
resource provenance versus task utility; authoring versus performance outcomes;
creator usability versus recipient access. Rejected blanket gap-before-solution
rules, mandatory creativity scales, generic intercoder-reliability demands for
reflexive interpretation, unverified statistical reanalysis and claims about unseen
supplements. Source-version differences remain explicit. Two internal numerical
discrepancies were visually checked and left unresolved rather than repaired.

Counts and links were checked against the manifest; the queue count was corrected
during review because these five were not drawn from the original award queue.
English/Korean READMEs and the persistent plan now distinguish 19 accepted additions
from 81 remaining. Paragraph-role analyses do not increase numeric length samples.
Next: integrate writing instructions and run focused semantic probes before the
next acquisition batch. No private PDFs or Claude transcripts are published.

## E04b — instruction integration and review limit (2026-10-31)
Integrated source-located guidance for mixed-origin resources, bundled utility
comparisons, creative authoring, creator/recipient evidence, pictorial arguments
and relational conceptual extension. Root compared the four modules with the five
accepted notes. Avoided mandatory topic-first paragraphs and universal creativity
measures; retained a positive contribution-first drafting instruction.

The subsequent Claude subscription critique returned its five-hour usage limit,
not a completed review. No model execution or advice is claimed for that request.
Four semantic cases are prepared but unexecuted; the behavior report retains this
limit. The earlier five individual-paper critiques remain completed. No API billing
fallback. Source acquisition can proceed while the independent module review waits.
Installer and LaTeX-audit suites passed 18 tests; manifest-index parity and whitespace
checks passed. These checks establish package/audit regressions, not writing quality,
live host discovery or successful manuscript compilation.

## E05a and checkpoint 020 — 2026-10-31
Read P135's entire main text (pp.1–21) and inspected five rendered pages. Accepted
a root-reviewed analysis without claiming a Claude critique. Verified Impact
Recognition in the official program and retrieved Crossref count 106 with date
and metric. Distinguish accounting denominators, operational proxies, observed
associations and critical/normative interpretation. Reporting inconsistencies were
visually checked and retained rather than silently repaired.

Completed the 20-addition balance audit and explicit AI-topic sensitivity coding.
The remaining 80-paper allocation prioritizes missing knowledge objects, multiple
venues and non-AI topics. Both READMEs, corpus/index and persistent plans reflect
128 accepted papers. E04 semantic checks remain pending; no numeric length sample
was expanded.
A fresh one-item request to the CSCW masterpiece collection timed out after eight
seconds; no collection contents were inferred. Final metadata checks allow existing
null DOI fields and verify uniqueness of all non-null DOIs, analysis paths, generated
index parity and checkpoint totals.

## Structural-analysis correction and count-target change — 2026-10-31
The user clarified that analysis must compare actual sections, subsections,
paragraph roles and sentence flow across diverse contribution types; UIST and DIS
were examples, not boundaries. Auditing the existing guides showed evidence
calibration was more developed than usable hierarchical architectures. Added a
separate plan spanning eleven families and explicitly distinguished full-text
paper notes from deeper structure maps.

The user then superseded the 208-paper target. Retained the historical expansion
record but removed the current 80-paper quota from active planning and both READMEs.
New papers will be selected to resolve structural gaps rather than meet a count.

S01 re-reads Wheeler's actual nested hierarchy and all paragraphs in four ideation
subsections; S02 re-reads the pictorial's visual/case hierarchy and complete selected
paragraph sequences. Each maps two complete sentence flows. These source-specific
maps do not yet establish a cross-paper norm. No Claude critique or numeric length
measurement is claimed for this stage. Continue with contrasting architectures and
remaining contribution families before declaring the writing support complete.

## First hierarchical architecture integration — 2026-10-31
Added S03 formative-first system, S04 intervention comparison and S05 sociotechnical
interpretation, each with recovered source hierarchies, complete selected subsection
paragraph maps and two sentence maps. S01–S05 demonstrate different argument roles
for systems, participant material, design processes and evaluation. They do not
constitute complete family coverage or new quantitative length measurements.

Added a selectively loaded architecture guide and connected it to outline/structural
drafting workflows. It distinguishes source observations from conditional drafting
plans and requires subsection purpose, paragraph support and logical handoffs.
Remaining families and within-family contrasts stay explicit. Root reviewed source
passages; no unavailable Claude review is claimed.

## Review, method-hybrid and critical architectures — 2026-10-31
Added S06–S08 after re-reading source hierarchies and complete mapped subsections.
The review map distinguishes themes from a relational model; the method map separates
instrument construction, manual audit and secondary automation; the critical map
tracks evaluative questions, reframing and practical argument without invented IMRaD.
These alternatives now appear in the selectively loaded architecture guide.
Eight mapped cases do not fulfill the full family/variant coverage gate. Next are
participatory/infrastructural, historical, resource and concept-development contrasts,
followed by within-family alternatives and executable writing probes.

## Infrastructure, resource, history and conceptual exploration — 2026-10-31

Reviewed S09–S12 against existing source analyses and freshly re-read passages.
Added conditional architectures for maintenance-centered intervention, resource
characterization and utility, cross-period historical interpretation, and concept
development through illustrative design. Repaired blank lines splitting the map
index into separate Markdown table fragments. Current count remains 128 papers,
with twelve deeper selected-passage maps. The user explicitly delegated sample-size
judgment: further acquisition is driven by unresolved structural decisions, not 200
or a replacement quota of 130. Claude review is not claimed for these additions;
the subscription limit previously prevented a new review. Root review continues.

## Bilingual README redesign — 2026-10-31

Rewrote README.md and README.ko.md around newcomer questions: purpose, concrete
writing outputs, contribution-dependent architecture, project-folder installation,
and actionable prompts. Added a four-level planning explanation and distinguished
128 full-text notes from twelve selected-passage structure maps. Preserved the
cover/logo, source-rights notice and visual provenance. Both languages expose the
same four remaining priorities and measured host/behavior limitations.

Root verified local file links (20 per language), matching corpus totals, installation
commands against implementation documentation, and language parity. All 18 automated
installer/auditor tests and corpus-index verification passed. Fixed Markdown hard-break
whitespace flagged by diff checking. Claude Opus 5.5 medium critique was requested
with verified claude.ai/Pro authentication, but the subscription five-hour limit
prevented the review; no API fallback was used. Final review was performed by root.

## One-off Gemini 4 High review and root integration — 2026-10-31

Ran one agy request with the existing OAuth login and selected
`gemini-4-argon-high` / high effort. Runtime reported successful silent auth,
selected Gemini 4 Argon (High), SUCCESS and one turn. The reviewer read a supplied
14-file packet; this was not an installed-skill behavior test. See the public
[brief](archive/reviews/2026-10-31-gemini-brief.md) and
[root assessment](archive/reviews/2026-10-31-gemini-assessment.md).

Root checked all eight findings. Fixed the stale eight-versus-twelve coverage note,
scoped review count audits, added positive contribution framing and an explicit
pre-results literature-gap reminder, expanded core-body guidance, and added a
fictional two-paragraph excerpt/handoff example. Updated both READMEs with directory
switching, explicit skill-file fallback and backup guidance; clarified terminology.
The review's proposed test answers contained unsupported technical details and
overspecified outlines. Root corrected them into pending probe specifications;
no additional model test, source analysis or measured prose sample is claimed.

Verification after changes: 18 installer/auditor tests passed; corpus index matched;
README/review-document local links resolved; git diff whitespace check passed.
Ordinary-host discovery, broader architectural editing and within-family source
contrasts remain open. The model's causal explanation of defensive prose is a
hypothesis, not a result established by the existing trials.

## Bilingual README visual presentation — 2026-10-31

Redesigned the GitHub-facing presentation with a centered brand header, descriptive
badges, compact navigation, the existing editorial cover and an earlier quick start.
Five detailed prompts per language now use native details/summary disclosures.
Validation limitations and development priorities remain visible. No endorsements,
usage statistics or fabricated CI badges were added.

Added an original SVG explanation of section/subsection/paragraph/sentence planning,
in English and Korean with separate narrow-screen layouts. The existing generated
cover remains unchanged and is the only decorative illustration. Diagram sources
and a standard-library generator are versioned; provenance is recorded in assets.
Reviewed uv and Anthropic Skills READMEs as navigation/onboarding references, without
copying their artwork or making comparative performance claims.

Validation: both documents rendered through GitHub's Markdown API, including picture
and details elements. Inspected screenshots in a local GitHub-like stylesheet at
1120px and 390px, including a dark-background preview; this is not a claim of an
exact live GitHub UI screenshot. All images loaded. Both narrow layouts selected
the mobile SVG and reported scrollWidth = innerWidth = 390. A prompt disclosure
opened successfully. Checked local links, SVG XML, five balanced disclosures per
language, corpus-index consistency and git diff whitespace. Preview artifacts remain
local, and only the dedicated review browser session was closed.

## Gemini implements; root reviews — visual follow-up, 2026-10-31

At the user's explicit direction, Gemini 4 Argon (High) directly edited the bilingual
READMEs and diagrams in an isolated checkout. Root verified image-read tool records,
inspected generated diagrams and complete GitHub-Markdown-API previews, then adopted
the design. Root's earlier provisional layout edits were not used. One added
hypothetical diff was rejected because it modeled an unsupported assertion followed
by a citation TODO (and Markdown emphasis in a TeX example).

Accepted: compact header, Frame/Draft/Revise overview, visible core install guidance,
folded project layout, structure navigation and a contribution-first connected diagram.
The raster cover is unchanged. Diagram replay, XML, links, disclosures, mobile layout,
image loading, corpus-index consistency and whitespace checks passed. Detailed
[delegation and review record](archive/reviews/2026-10-31-gemini-visual.md) distinguishes source
critique, actual Gemini edits and root's final visual/semantic checks.

## Plan review, paired A/B and README rewrite — 2026-11-03

Claude Opus 5.5 reviewed the skill and proposed an eleven-item plan. Codex
`gpt-6-astra` (medium) and Antigravity `gemini-4-argon-high` reviewed it read-only.
Both showed that roughly a third duplicated existing guidance (positive-contribution
rule, offline structure-map summaries, HCI-TODO detection, P125/P134 exemplars),
and found defects the plan missed: the installer copied hidden/bytecode files, and
`--setting-sources ''`/`--restricted` explained the earlier discovery failure. The
plan was reordered to measure before adding rules; venue-convention, examples-file,
footer-checklist, SKILL.md rewrite and exemplar-replacement items were dropped.

Measured first: a paired runner (`run_ab.py`) compared no-skill and skill outputs on
four cases; Codex and Gemini rated blinded packets. Scoped edits tied; both
conditions turned unreported details into claims of absence. Only that observed
failure motivated a new evidence-contract paragraph. A probe-scenario leak in
`paragraphs.md` was found and removed. After revision, both raters preferred the
skill on the two drafting probes (masked ratings: 0–1 vs. 3–7 unsupported details).
A later Gemini review found that HCI-TODO syntax unblinded raters; packets now mask
it and ratings were redone. It also found `--todos` hiding unreadable includes and
three examples contradicting the new rule; all were fixed. Claude Code discovery was
verified for unnamed English and Korean HCI requests without `--restricted`.

READMEs were rewritten for first-time readers with a Codex-drafted workflow diagram;
Codex checked claims against the repository and guarantees were softened to
guidance. Limits: one run per cell, one drafting model, model raters only, reused
probes. Codex/Antigravity live editing remains untested.

## Comprehensive audit, S13–S20 maps, single-column measurements, and NLP report — 2026-12-12

- **Tooling & metadata reconciliation:** Audited [latex_audit.py](../skills/hci-academic-writing/scripts/latex_audit.py), fixing four concrete bugs (BibTeX `%` truncation inside quoted/braced values, dotted `\input`/`\include` targets, `\iff` false-positive conditional counting, and stripped empty `\label`/`\bibitem` keys plus broader `\cite`/`\ref` variants) covered by 4 new regression tests (`16` LaTeX audit tests + `10` install tests = `26` passing). Fixed stale `107`/`112` counts in `build_corpus_index.py`, `corpus.md`, `synthesis.md` (with `E05a`), and `measurements/README.md`, linked missing `P132`/`P115` DOIs in `architectures.md`, and updated `architecture-probes.md` status to reflect single-run paired pilot checks.
- **Within-family structure maps (`S13–S20`) & skill integration:** Added eight 4-level structure maps verified against `.local/papers/` PDFs (`S13` `P43`, `S14` `P44`, `S15` `P55`, `S16` `P16`, `S17` `P122`, `S18` `P62`, `S19` `P68`, `S20` `P12`) completing initial coverage of all 11 families in [roadmap.md](roadmap.md). Added a Quick Architecture Selector table and all eight contrasts into [architectures.md](../skills/hci-academic-writing/references/architectures.md) and synthesized within-family trade-offs in [synthesis.md](../research/synthesis.md).
- **Single-column body/section expansion (7 → 12 papers):** Added [measure_single_column_sections.py](../scripts/measure_single_column_sections.py) and verified disjoint normalized page spans (`P09` 7,438; `P118` 9,802; `P123` 13,029; `P134` 7,003; `P135` 12,419 tokens) against `research/corpus.json` SHA-256 digests (`--check`: 5 pass), updating `word-budgets.md`, `measurements/README.md`, and `build_corpus_index.py`/`corpus-index.md`.
- **Reproducible stdlib NLP & bilingual/analytical SVGs:** Built [analyze_corpus_nlp.py](../scripts/analyze_corpus_nlp.py) (`nlp-analysis.json`) and [build_analysis_visuals.py](../scripts/assets/build_analysis_visuals.py) (`corpus-landscape-en.svg`, `corpus-landscape-ko.svg`, `rhetorical-map-en.svg`, `route-distinctive-terms-en.svg`, `section-profiles-en.svg`). All five SVGs were rendered to `.local/visual-preview/*.png` with headless Google Chrome, visually inspected, adjusted to remove text/pill collisions and heatmap border overflow, re-rendered, and re-verified (`--check`: 5 SVGs pass). Authored [analysis-report.md](../research/analysis-report.md) and updated bilingual READMEs, explicitly keeping purposive-sample notes distinct from SIGCHI population norms and never pooling across Protocols A–D.
- **Visual paper-structuring schematic & optional skill blueprint:** Extended [build_analysis_visuals.py](../scripts/assets/build_analysis_visuals.py) with bilingual 4-stage structuring diagrams (`paper-structuring-flow-en.svg`, `paper-structuring-flow-ko.svg`, `--check`: 7 SVGs pass, Chrome-inspected), added `Optional schematic blueprint (visual spine before prose)` under outline planning in [architectures.md](../skills/hci-academic-writing/references/architectures.md), documented a conceptual visual-tool architecture (without adding runtime UI bloat) in [analysis-report.md §7](../research/analysis-report.md#7-visual-paper-structuring-blueprint--conceptual-system-design), and embedded the schematic diagrams in `README.md` and `README.ko.md`.

## Independent review of `3d755be..b287625` — 2026-12-12

Re-ran all local checks (install 10, LaTeX audit 16, corpus index, NLP and SVG `--check`) and, with
local PDFs, `measure_single_column_sections.py --check` and `verify_measurements.py` (26/26); all
reproduced byte-identically. Section-start/end boundaries of the five Protocol D papers were
inspected and match real headings. Fixes from the review:

- `latex_audit.py`: two regressions against the pre-range version. `\input{foo}` now prefers
  `foo.tex` over a bare `foo` (TeX/kpathsea order), and a whole-line `%` comment between BibTeX
  fields no longer swallows later entries. Two regression tests added (28 local tests).
- `analyze_corpus_nlp.py` / `measure_single_column_sections.py`: `--out` outside the repository no
  longer raises after writing.
- `analysis-report.md`: corrected the TF-IDF vocabulary description (3,722 terms at `min_df = 2`;
  2,670 is the log-odds vocabulary), replaced the unsupported "41%–71%" Methods+Findings range with
  the computed 54.6%–81.1% (adding the omitted P64), and narrowed claims: log-odds terms partly
  restate route labels and paper topics; the ethics motif measures notes, not source papers
  (`positionality|reflexiv*` alone: artifact 0/30, quantitative 0/18); 21 of 57 dependency-motif
  matches come only from generic phrases such as "before the"; routes/ files were not revised from
  the NLP output.
- `paper-structuring-flow-{en,ko}.svg`: removed regex-match percentages presented as evidence for
  the dependency gate and claim–evidence ledger.
- `architectures.md` and `S19`: removed "CHI 2017 Best Paper" for P68, which `corpus.json` records
  as unverified.
- `roadmap.md`: restored a sentence split by the inserted checkpoint section.

Open (not changed): the new selector and eight architecture contrasts have no behavior test;
motif regexes and the log-odds stoplist still need a label/topic ablation before further use.

## Corpus analysis extensions after the independent review — 2026-12-12

- **Robustness of note-level NLP** (`analyze_corpus_nlp.py`, `robustness`): leave-one-out
  nearest-centroid route recovery reaches 76.3% balanced accuracy (permutation p = 0.001), 65.4%
  without 24 route-label words; method notes are not separable and resource notes depend on label
  words. Centroid similarity tracks route size (Spearman 0.79), so a size-neutral note-pair cosine
  with within-route bootstrap was added. A first bootstrap of centroid cosine was discarded because
  resampling with duplicates biases centroid cosine downward. Motif regexes were revised
  (dependency without generic phrases; ethics split into reflexivity and power/harm vocabulary).
- **Coded structure spines** (`spines.json`, `analyze_structure_spines.py`): single-analyst
  role coding of S01–S20 top-level sections; 6/20 collapse to O-L-M-F-D-C and family does not
  predict the top-level spine (p = 0.33).
- **Skill evidence usage** (`analyze_evidence_usage.py`): 89/128 notes cited; artifact and
  qualitative notes least used in proportion; award status does not change citation rate.
- Three new SVGs (`robustness-checks`, `structure-spines`, `evidence-usage`) were rendered in
  headless Chrome and inspected; bilingual READMEs, the analysis report (§4b, §5b, §5c) and
  `assets/README.md` were updated. Not done: human validation of the spine coding and any
  behavior test of these outputs as drafting aids.

## Introduction moves, flow atlas and outline comparison — 2026-12-12

- **Flow atlas** (`flows.json`, `build_flow_atlas.py`): condensed argument path for each of the
  twenty maps, rendered as a bilingual atlas and as a generated Mermaid block in every map; the
  Mermaid blocks were rendered with mermaid.js without errors.
- **Introduction moves** (`intro-moves.json`, `analyze_intro_moves.py`, `build_intro_anatomy.py`):
  single-analyst coding of 75 notes with ten CARS-derived moves. Gap before response in
  38/38, contribution statement closing in 35/38, 59 distinct orders; method/findings previews
  69% empirical vs 25% systems. `sections.md` gained a general paragraph stating these
  regularities; no paper IDs were added, so evidence usage is unchanged.
- **Outline comparison** (`scripts/compare_outline.py`, 8 tests): keyword role inference for
  `\section` titles, include-following with cycle and outside-project guards, and ranked
  `S01–S20` matches with order differences. Repository tool only.
- Not done: human validation of move and flow coding.

## Outline tool validation on arXiv sources — 2026-12-12

- Ran `compare_outline.py` on 17 corpus arXiv sources and 38 unseen recent `cs.HC` manuscripts
  ([record](outline-validation.md)). Before revision: 37/38 roles agreed with the single-analyst AI spine coding for
  five mapped papers (one unrecognized), 6.6% and 17.3% of titles unrecognized.
- Revisions: added generic keywords found in the tuning set; from the unseen set, skipped
  back-matter statements (AI-use disclosures, ethics statements, funding, data availability) and
  treated sections after the first conclusion as appendices. After: 2.5% and 8.6% unrecognized;
  the unseen figure is no longer strictly held-out. Three tests added (39 in total).
- A ten-manuscript spot check found two wrong roles, both journal-style method subsections.
- `sections.md`: replaced "your purpose" with "the paper's purpose".

## Outline parser fixes, blind AI second-coder κ, Antigravity A/B probes, and interactive atlas — 2026-12-12

- **Pre-existing markdown defects fixed:** Replaced uninterpolated Python placeholders (`{gb[...]}`,
  `{d[...]}`) left in `docs/review-log.md` and `research/synthesis.md`, updated stale `7` body-section
  counts in `research/synthesis.md` and `research/coverage-audit.md` to `12`, added `build_analysis_visuals.py --check`
  to the SVG replay rows in `assets/README.md`, and replaced misleading "hand coding" wording across
  `README.md`, `README.ko.md` and `docs/outline-validation.md` with "single-analyst AI spine coding".
- **`compare_outline.py` fixes & 56-source arXiv replay (+4 tests → 43 total):** Added IEEE VGTC
  `\firstsection` parsing (recovering omitted `Introduction` headings in `2611.37505`, `2611.40717`
  and `2612.00309`, two of which were in the 10-paper spot check), `\backmatter` /
  `\begin{appendices}` / bibliography cutoffs (preventing `2611.37021`'s post-`\backmatter` inline
  Supplementary Information sections `S1–S12` from being misread as main-body method/findings
  headings), method-setup and bare-`User Study`-before-`Results` disambiguation, and `--project-dir`
  for nested root files (`2611.39986`). Re-measured outside `/tmp` without executing any downloaded
  files: tuning `2.5%` (`3/121`, `38/38` mapped role agreement), unseen `7.0%` (`18/258`; `6.8%`
  `18/264` with `--project-dir`), 0 missing introductions and 0 wrong recognized roles in the
  10-manuscript spot check ([outline-validation.md](outline-validation.md)).
- **Independent blind AI second-coder check (`Cohen's κ`, NOT human validation):** Coded stripped raw
  `S01–S20` maps and all 128 `P01–P135` notes in isolated blind subagents audited via
  `transcript.jsonl` (`0` reads of `spines.json`, `flows.json`, `intro-moves.json`, measurements or
  reports), preserving primary files untouched ([second-coder.json](../research/structure-maps/second-coder.json),
  [analyze_intercoder_reliability.py](../scripts/analyze_intercoder_reliability.py) →
  [intercoder-reliability.json](../research/measurements/intercoder-reliability.json)). Top-level
  spine 7-role `κ = 0.9609` (`145/150`, `20/20` section counts identical; 4/5 disagreements in RtD),
  fixed flow nodes `κ = 0.9404` (`101/106`), end-to-end flow role presence `κ = 0.5744` (Coder 1
  omits leading `O` in 17/20 summaries), shared 75-note intro move presence `κ = 0.6680`, and
  128-note inclusion `κ = 0.0657` (`75/75` shared plus `50` additional prose-described introductions
  eligible under Coder 2; `G < R` replicates at `95.3%` / `93.2%`, `sections.md` softened from
  "every case" to "nearly every case").
- **Paired A/B test of Quick Architecture Selector & Introduction guidance:** Added probes C–F
  (`selector-rtd`, `selector-audit`, `intro-system`, `intro-empirical`) and `--host codex` support
  to `tests/behavior/run_ab.py` plus internal-ID masking in `blind_ab.py`. Because both Claude Code
  and Codex CLI returned 5-hour subscription usage-limit errors (`resets 2026-12-13 00:50–00:51 KST`)
  and paid API fallback is prohibited, live editing was executed across 8 isolated Antigravity
  projects (`0` path escapes, `0` `latex_audit.py` errors, `architectures.md` and `sections.md`
  loaded in `4/4` skill runs). Blinded X/Y rating preferred `skill` on `4/4` cases (`0–1` vs. `0–4`
  unsupported details; same-model-family rater and residual `TODO(...)` cue caveats disclosed in
  [ab-report.md](../tests/behavior/ab-report.md)). Not verified: Claude Code and Codex execution on
  probes C–F, and human rater evaluation.
- **Offline bilingual interactive atlas:** Built [build_interactive_atlas.py](../scripts/assets/build_interactive_atlas.py)
  generating zero-dependency [docs/atlas.html](atlas.html) (`--check`), inspected in headless Chrome
  at desktop (`1360px`) and mobile (`390px`) widths with automated E2E DOM filter/tab/modal checks.

## Modern figure system, contribution-guide figures and Korean documentation — 2026-12-15

- **Shared design system:** Added [design.py](../scripts/assets/design.py) (palette, six functional-role
  and nine route colours, type scale, text wrapping, card/pill/badge/arrow/icon primitives,
  per-locale string tables). Rebuilt the workflow and writing-levels README diagrams (desktop + mobile)
  and restyled every analysis figure ([build_analysis_visuals.py](../scripts/assets/build_analysis_visuals.py),
  [build_flow_atlas.py](../scripts/assets/build_flow_atlas.py), [build_intro_anatomy.py](../scripts/assets/build_intro_anatomy.py))
  without changing any number, scale, ordering, statistic or caveat; all `--check` modes pass.
  The six English-only analysis figures were renamed `-en.svg` and gained `-ko.svg` versions.
- **Contribution-guide figures:** [build_route_figures.py](../scripts/assets/build_route_figures.py) renders an
  argument arc and a claim–evidence ledger for each of the nine route guides, plus a route chooser for
  the contribution catalogue (38 SVGs, EN/KO), from JSON specs distilled from the guides. They ship in
  `skills/hci-academic-writing/references/figures/` so installed guide links stay self-contained.
  Every render was inspected as a PNG in headless Chrome in both languages and iterated until no
  text overflowed or collided.
- **Korean documentation:** Added `.ko.md` siblings with an EN/KO switcher for 75 human-readable
  documents (skill, references, nine guides, docs, research reports, methodology, structure maps,
  test reports, archive); per-paper analysis notes remain English. A consistency pass harmonized
  terminology, structure-map headings and anchors. `SKILL.ko.md` has no frontmatter, so hosts still
  load only `SKILL.md`. Markdown globs in `analyze_corpus_nlp.py`, `analyze_evidence_usage.py`,
  `build_flow_atlas.py`, `build_interactive_atlas.py` and `compare_outline.py` skip `*.ko.md`;
  `nlp-analysis.json`, `structure-spines.json` and `evidence-usage.json` checks still pass unchanged.
- **Atlas:** [atlas.html](atlas.html) uses the shared colours, shows each guide's arc and ledger in the
  reader, and in Korean mode reads the Korean guides.
- **Not verified:** rendering in every GitHub theme and font environment (figures use system-font
  fallbacks); one pre-existing Windows path-separator assertion in the LaTeX-audit test remains (it passes on POSIX).

## Plain academic prose and anti-AI/Claude style guidance — 2026-12-15

- **New bilingual style reference:** Added
  [prose-style.md](../skills/hci-academic-writing/references/prose-style.md) and
  [prose-style.ko.md](../skills/hci-academic-writing/references/prose-style.ko.md), distinguishing
  peer-reviewed corpus studies of LLM academic writing (Kobak et al. *Science Advances* 2025;
  Liang et al. *Nature Human Behaviour* 2025; Reinhart et al. *PNAS* 2025; Juzek & Ward 2025)
  from practitioner/editorial heuristics (`WP:AISIGNS`, Claude-specific "Claudespeak" habits,
  plain-academic-English principles, and corpus negative style example `P25`). Covers side-by-side
  AI/Claude vs. well-written HCI prose comparisons, syntactic tics, inflated lexicon replacements,
  plain-English unpacking of nominalizations, HCI rhetorical-move phrasings, three hypothetical
  Before/After rewrites (AI/Claude hype, dense academese, and defensive disclaimer soup), and a
  five-step pre-delivery pass without turning guidance into a mechanical word blacklist.
- **Skill integration:** Connected `prose-style.md` / `prose-style.ko.md` into
  [SKILL.md](../skills/hci-academic-writing/SKILL.md) /
  [SKILL.ko.md](../skills/hci-academic-writing/SKILL.ko.md) for drafting and local polish,
  [paragraphs.md](../skills/hci-academic-writing/references/paragraphs.md) / `.ko.md`, and
  [korean-drafting.md](../skills/hci-academic-writing/references/korean-drafting.md) / `.ko.md`
  (guarding against AI-polishing inflation during Korean-to-English drafting).
- **Prose-style revision probes (specification only):** Added bilingual
  [prose-style-probes.md](../tests/behavior/prose-style-probes.md) / `.ko.md` and leak-free ACM
  fixture `tests/behavior/fixture-prose-style/` (`scrub-claudespeak`, `unpack-academese`,
  `de-defensify-results`). Verified `latex_audit.py` returns `0` errors on the fixture.
- **Synchronized artifacts & checks:** Regenerated `evidence-usage.json` (`20` scanned files,
  `90/128` cited notes, `38` uncited, `191` file citations), `assets/evidence-usage-{en,ko}.svg`,
  and `docs/atlas.html`, and reconciled counts across `README.md`, `README.ko.md`,
  `research/analysis-report.md` and `research/analysis-report.ko.md`. Installer (`10/10`) and
  outline-compare (`15/15`) tests plus all reproducibility `--check` scripts pass (the same
  pre-existing Windows separator failure in `test_latex_audit.py` and the `.ko.md` switcher diff in
  `build_corpus_index.py --check` remain unchanged and outside scope).
- **Not verified:** Live paired with/without-skill runs of `prose-style-probes` on Claude Code,
  Codex or Antigravity, and human blind evaluation of prose quality remain open.

## Korean figure translation polish and cross-cutting guide figures — 2026-12-15

- **Natural Korean figure translations:** Audited and refined Korean labels across all 38 route
  figures (`build_route_figures.py`, `route_figures/*.json`), `build_analysis_visuals.py` (fixing
  a garbled `"생태 · 설계 근거"` label in `paper-structuring-flow-ko.svg` and aligning terms such
  as `논증 흐름`, `주장–근거 대응표`, `핵심 원칙`, `논거`), `build_intro_anatomy.py`,
  `build_workflow_diagram.py`, `build_readme_diagrams.py`, and `flows.json`. English figures
  remained byte-identical.
- **New cross-cutting guide figures (`design.py`):** Added
  [build_guide_figures.py](../scripts/assets/build_guide_figures.py) (`--check`) generating six
  self-contained SVGs in `skills/hci-academic-writing/references/figures/`:
  `section-matrix-{en,ko}.svg` (contribution × section map), `section-essentials-{en,ko}.svg`
  (what belongs in each section and traps to avoid), and `prose-craft-{en,ko}.svg` (plain
  academic prose vs. AI/Claude default style + five-step prose pass). Embedded them into
  `architectures.{md,ko.md}`, `sections.{md,ko.md}`, `prose-style.{md,ko.md}`, `README.{md,ko.md}`
  and `assets/README.{md,ko.md}`, and harmonized Korean alt text across all nine `routes/*.ko.md`.
- **Visual and automated verification:** Rendered all six new SVGs plus representative refreshed
  Korean figures to native-viewBox PNGs in headless Chrome (`--headless=new`) and inspected them
  visually, refining column header contrast, row-aligned question boxes, and non-breaking spaces.
  Rebuilt `docs/atlas.html`; all unit tests (`tests/install` 10/10, `tests/outline-compare` 15/15),
  local link checks, and `--check` scripts pass.