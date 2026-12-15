<p align="center">
  <img src="assets/logo.svg" width="60" alt="HCI Academic Writing Skills logo">
</p>

<h1 align="center">HCI Academic Writing Skills</h1>

<p align="center">
  <strong>Build the argument. Shape the paper. Revise the prose.</strong><br>
  An agent skill that helps Codex, Claude Code and Antigravity write HCI papers<br>
  the way the contribution needs, with explicit guards against unsupported claims.
</p>

<p align="center">
  <a href="skills/hci-academic-writing/SKILL.md"><img src="https://img.shields.io/badge/Agent_Skill-HCI_Writing-4f46e5?style=flat-square" alt="Agent skill for HCI writing"></a>
  <a href="#what-has-been-tested"><img src="https://img.shields.io/badge/Local_tests-43_passing-0d9488?style=flat-square" alt="43 local installer, audit and outline tests pass"></a>
  <a href="docs/installation.md"><img src="https://img.shields.io/badge/Python-3.9%2B-64748b?style=flat-square" alt="Installer requires Python 3.9 or later"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-db2777?style=flat-square" alt="MIT license"></a>
</p>

<p align="center">
  <a href="README.ko.md">한국어</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#guides-by-contribution">Guides by contribution</a> ·
  <a href="#how-sections-shift-and-what-each-needs">Sections</a> ·
  <a href="#plain-academic-prose-without-aiclaude-padding">Prose style</a> ·
  <a href="#what-you-can-ask">Examples</a> ·
  <a href="#what-has-been-tested">Testing</a> ·
  <a href="docs/atlas.html">Interactive atlas</a>
</p>

<p align="center">
  <img src="assets/editorial-cover.png" width="760" alt="Editorial illustration of diverse research evidence becoming a coherent manuscript">
</p>

<p align="center"><sub>CHI · CSCW · UIST · DIS · IUI &nbsp;/&nbsp; Systems · Empirical · Sociotechnical · RtD · Concepts · Reviews</sub></p>

You keep your manuscript where it is. The agent works in that folder and edits the `.tex` files you upload to Overleaf; the skill tells it **how HCI papers argue** and **how to handle what your material does not say**. You supply the notes, results and the task. You stay the author.

## Why use a skill instead of just asking an AI?

General-purpose models produce fluent text, yet default to generic structures, plausible-sounding fabrications and recognizable AI/Claude phrasing. The skill adds explicit guidance for four risks that matter in HCI papers:

| | Writing risk | What the skill asks the agent to do |
|---|---|---|
| **Structure** | Defaulting to Introduction → Method → Results for every paper | Choose the structure from the **knowledge contribution**: a system, an interpretive account, a design inquiry, a concept or a review each argue differently |
| **Evidence** | Turning "results are not available" into "no evaluation was performed", or adding "semi-structured" to interviews (both seen in our tests) | Keep **unknowns as unknowns**: say only what the material supports and leave the rest as `% HCI-TODO[evidence]: …` |
| **Claims** | Listing activities as contributions ("we interviewed, we built, we evaluated") | State **what readers learn**, with the boundaries that change how it should be read |
| **Prose** | Falling into verbose AI/Claude phrasing (*"not merely X; it is Y"*, *"It is worth noting"*, trailing `-ing` significance tags, hollow buzzwords) or defensive disclaimer stacks | Write **plain, concrete academic prose** ([`prose-style.md`](skills/hci-academic-writing/references/prose-style.md)): recognizable actors, specific verbs, direct contrasts and clean scope boundaries |

A small request stays small: polishing one paragraph does not trigger a whole-paper plan.

<picture>
  <source media="(max-width: 600px)" srcset="assets/workflow-en-mobile.svg">
  <img src="assets/workflow-en.svg" width="1000" alt="Workflow: you supply notes, draft and scope; the agent with the skill routes by contribution and loads only the needed guides; it edits the .tex files and leaves unknown facts as HCI-TODO comments; latex_audit.py --todos lists what remains; you review every claim.">
</picture>

## Quick start

You need a manuscript folder, an AI coding agent (Codex, Claude Code or Antigravity) and **Python 3.9+** for the installer. No third-party packages.

**1. Get the skill**

```sh
git clone https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills.git
cd HCI-Academic-Writing-Skills
```

**2. Install it into your paper folder** (replace `/path/to/paper`)

```sh
# Claude Code
python3 scripts/install_skill.py --host claude-code --scope project --project-root /path/to/paper --apply

# Codex
python3 scripts/install_skill.py --host codex --scope project --project-root /path/to/paper --apply
```

Leave out `--apply` to preview without writing anything. For Antigravity use `--host antigravity-app`, `antigravity-ide` or `antigravity-cli`. The installer never overwrites an existing different copy.

**3. Open your paper folder and ask**

```sh
cd /path/to/paper
```

Start a new agent session there and describe the task in plain words:

> Our CHI paper's related-work section in sections/related-work.tex reads like a list. Reorganize it around the problem we address. Keep every claim attached to its citation.

In a limited Claude Code check with project settings enabled, the skill was selected automatically for unnamed HCI requests in English and Korean ([discovery check](tests/behavior/ab-report.md#discovery-check-2026-11-03)). To be sure, and in Codex or Antigravity, start with "Use hci-academic-writing." and confirm that the agent reads its `SKILL.md`.

<details>
<summary><strong>Installed layout, updates and other options</strong></summary>

Your manuscript keeps its layout; the skill is added as a hidden folder:

```text
my-paper/
├── main.tex
├── sections/
├── references.bib
└── .claude/skills/hci-academic-writing/   # .agents/skills/ for Codex and Antigravity
    ├── SKILL.md
    ├── references/
    └── scripts/latex_audit.py
```

- The guidance and checker are installed locally; the full research corpus is not needed. Whether your agent needs a network connection depends on its host and model. The ACM template and TeX toolchain are not included.
- **Updating:** move the old copy out of any folder the agent scans for skills, then install again. Do not leave a renamed backup inside a skill folder.
- Personal (global) installs, exact paths per host and tested behavior: [installation and compatibility](docs/installation.md).

</details>

## What you can ask

Tell the agent the root file, what it may edit, what evidence it has and any word limit. Name the venue and track when format matters.

<details>
<summary><strong>Plan a paper beyond generic headings</strong></summary>

> Read main.tex and my study notes. Identify the primary contribution and propose an outline suited to it. For every section, give its purpose and subsection order. For the central section, plan each paragraph's claim, supporting material and handoff to the next paragraph.

</details>

<details>
<summary><strong>Turn interview findings into an interpretive discussion</strong></summary>

> Draft sections/discussion.tex from the supplied interview findings. Explain how the relationships we observed extend or complicate the concepts already introduced. Keep participant accounts, our interpretation and proposed implications distinguishable. Do not turn every finding into a system requirement.

</details>

<details>
<summary><strong>Write a system evaluation without overclaiming</strong></summary>

> Draft the evaluation framing in sections/evaluation.tex from my notes. Keep the controlled study and the open-ended sessions separate, report each metric under its actual name, and mark any detail my notes do not contain as an HCI-TODO.

</details>

<details>
<summary><strong>Develop a research-through-design argument</strong></summary>

> Read the design diary and annotated artifact images. Organize the RtD argument around what making and reflection taught us. Propose subsections and paragraph roles that connect material encounters to design understanding, including unresolved tensions.

</details>

<details>
<summary><strong>Rewrite AI-sounding or dense prose into plain academic English</strong></summary>

> Revise sections/discussion.tex into plain, direct HCI prose. Cut inflated AI/Claude phrasing (contrastive binaries, empty significance wind-ups, trailing `-ing` clauses and hollow buzzwords) and unpack stacked abstract nouns, while keeping every claim, citation key and boundary intact.

</details>

<details>
<summary><strong>Compress a passage to a word limit</strong></summary>

> Cut the results paragraph in sections/results.tex to at most 150 words. Keep estimates, uncertainty, null results and analysis units. Report how you counted words.

</details>

<details>
<summary><strong>Draft from Korean notes or respond to reviewers</strong></summary>

> 연구 노트(notes/interview-ko.md)를 바탕으로 sections/findings.tex의 첫 번째 결과 문단을 영어로 써 주세요. 용어는 용어집을 따르고, 노트에 없는 내용은 HCI-TODO로 남겨 주세요.

> Map each comment in reviews.txt to an answer, the supporting evidence and the manuscript change. Make the edits that writing can honestly resolve, and list requests that need new analysis.

</details>

These are example requests, not measured results. The agent should preserve citation keys, labels, macros and anything outside the requested scope.

### Before you submit: list what is still open

The skill tells the agent to leave questions for you as `% HCI-TODO[category]: …` comments. The bundled read-only checker lists them across the TeX files it can reach through literal `\input`/`\include` paths. Run it from your manuscript folder; for Codex or Antigravity replace `.claude` with `.agents`, and use your own root file name:

```sh
python3 .claude/skills/hci-academic-writing/scripts/latex_audit.py main.tex --todos
```

Example output:

```text
sections/intro.tex:42 [hci_todo] [literature] support the claim that little prior work studies group dissent
sections/evaluation.tex:17 [hci_todo] [evidence] state whether cross-day recognition was assessed
2 unresolved marker(s) in 6 TeX files (evidence: 1, literature: 1)
```

Without `--todos` it also checks includes, labels, references and citation keys. It never edits or compiles your files.

## The structure follows the contribution

An interview study can inform a system, support a sociotechnical interpretation or develop a concept. Those papers need different arguments even when they share a method or a venue. The skill separates **contribution, method, topic, venue and manuscript form**, then plans four levels together:

<picture>
  <source media="(max-width: 600px)" srcset="assets/writing-levels-en-mobile.svg">
  <img src="assets/writing-levels-en.svg" width="1000" alt="Separate contribution from method, topic, venue and format, then plan section purpose, subsection questions, paragraph claims and evidence, and sentence connections together.">
</picture>

### Guides by contribution

Each contribution type has its own standalone guide in [`skills/hci-academic-writing/references/routes/`](skills/hci-academic-writing/references/routes/) — or browse all nine side by side with flows, spines and notes in the offline [interactive atlas (`docs/atlas.html`)](docs/atlas.html):

<p align="center">
  <a href="skills/hci-academic-writing/references/contribution-catalogue.md"><img src="skills/hci-academic-writing/references/figures/route-chooser-en.svg" width="1000" alt="Route chooser: ask what becomes newly possible, known or usable for readers, then open one of nine contribution guides — artifact, quantitative, qualitative, design, conceptual, method, resource, review or hybrid — each with its typical argument arc and example structure maps."></a>
</p>

Every guide opens with an **argument arc** (the sections a reader moves through and the question each must answer) and carries a **claim–evidence ledger** (which claims each kind of evidence can carry, and the trap to avoid). For example, the artifact guide:

<p align="center">
  <a href="skills/hci-academic-writing/references/routes/artifact.md"><img src="skills/hci-academic-writing/references/figures/artifact-arc-en.svg" width="49%" alt="Artifact argument arc: consequential limitation, positioning on capability dimensions, concept and walkthrough, mechanism and implementation, evaluation per claimed property, trade-offs and operating scope."></a>
  <a href="skills/hci-academic-writing/references/routes/artifact.md"><img src="skills/hci-academic-writing/references/figures/artifact-ledger-en.svg" width="49%" alt="Artifact claim–evidence ledger: implementation shows feasibility, benchmarks show technical performance, user comparisons show task outcomes, deployments show situated use, demos show expressive range — each with its typical overclaim."></a>
</p>

| Contribution & guide | One possible progression | Mapped exemplars |
|---|---|---|
| [**Artifact / System / Technique**](skills/hci-academic-writing/references/routes/artifact.md) | Capability contract → design rationale → implementation → capability-specific evaluation | [`S01`](research/structure-maps/S01-wheeler.md), [`S03`](research/structure-maps/S03-chart4blind.md) |
| [**Empirical — Quantitative**](skills/hci-academic-writing/references/routes/empirical-quantitative.md) | Inferential contract → design & measures → estimates & null results → warranted discussion | [`S04`](research/structure-maps/S04-group-experiment.md), [`S15`](research/structure-maps/S15-understanding-touch.md) |
| [**Empirical — Qualitative**](skills/hci-academic-writing/references/routes/empirical-qualitative.md) | Situated accounts → relationships & tensions → conceptual interpretation → scoped implications | [`S05`](research/structure-maps/S05-porous-design.md), [`S11`](research/structure-maps/S11-genealogy.md), [`S16`](research/structure-maps/S16-dataset-politics.md) |
| [**Design / Research through Design**](skills/hci-academic-writing/references/routes/design.md) | Situated practice → reflective lens → material or visual cases → cross-case interpretation | [`S02`](research/structure-maps/S02-design-bookkeeping.md), [`S09`](research/structure-maps/S09-turkopticon.md), [`S13`](research/structure-maps/S13-mechanical-sympathy.md), [`S14`](research/structure-maps/S14-morse-things.md) |
| [**Conceptual / Theoretical / Critical**](skills/hci-academic-writing/references/routes/conceptual.md) | Conceptual lineage → illustrative design or historical periods → differentiated argument → scope | [`S08`](research/structure-maps/S08-nondesign.md), [`S12`](research/structure-maps/S12-social-transparency.md), [`S19`](research/structure-maps/S19-interaction.md) |
| [**Method / Evaluation Framework**](skills/hci-academic-writing/references/routes/method.md) | Prior practice limit → methodological advance → derivation & assumptions → fit-for-purpose warrant | [`S07`](research/structure-maps/S07-criteria-audit.md), [`S20`](research/structure-maps/S20-toolkit-evaluation.md) |
| [**Dataset / Research Resource**](skills/hci-academic-writing/references/routes/resource.md) | Resource contract → construction & provenance → characterization → task utility & reuse bounds | [`S10`](research/structure-maps/S10-uicrit.md) |
| [**Literature Review / Synthesis**](skills/hci-academic-writing/references/routes/review.md) | Review question & form → selection warrant → thematic synthesis → conceptual agenda | [`S06`](research/structure-maps/S06-digital-legacy.md), [`S17`](research/structure-maps/S17-queer-review.md), [`S18`](research/structure-maps/S18-fitts-review.md) |
| [**Hybrid Contributions**](skills/hci-academic-writing/references/routes/hybrids.md) | Joint contribution contract → dependency gate → integrated stages → per-claim warrants | [`S03`](research/structure-maps/S03-chart4blind.md), [`S06`](research/structure-maps/S06-digital-legacy.md), [`S10`](research/structure-maps/S10-uicrit.md), [`S12`](research/structure-maps/S12-social-transparency.md) |

These are choices, not venue templates. See the [architecture selector](skills/hci-academic-writing/references/architectures.md) for when each spine helps (including optional Mermaid/arrow dependency schematics before drafting) and the [contribution catalogue](skills/hci-academic-writing/references/contribution-catalogue.md) for participatory change, critique, replication and boundary cases.

### How sections shift, and what each needs

The same conference publishes very different section spines: conceptual essays often drop standalone Methods, design/RtD papers interleave making and encounters, and system papers sometimes place Related Work late. Compare what each manuscript zone delivers across contributions ([architecture guide](skills/hci-academic-writing/references/architectures.md)):

<p align="center">
  <a href="skills/hci-academic-writing/references/architectures.md"><img src="skills/hci-academic-writing/references/figures/section-matrix-en.svg" width="1000" alt="Contribution by section matrix: compares opening, related work, core development, evidence or evaluation, and discussion across eight HCI contribution types, flagging where sections merge, distribute or drop."></a>
</p>

Inside each section, check the core reader question, essential ingredients and most common failure mode before expanding prose ([section guide](skills/hci-academic-writing/references/sections.md)):

<p align="center">
  <a href="skills/hci-academic-writing/references/sections.md"><img src="skills/hci-academic-writing/references/figures/section-essentials-en.svg" width="1000" alt="Section-by-section essentials: abstract, introduction, related work, method or system, findings or evaluation, and discussion and limitations, each with its reader question, must-deliver items and trap to avoid."></a>
</p>

All twenty mapped papers, grouped by structural family, show how argument paths differ even within one kind of contribution ([structure maps](research/structure-maps/README.md); each map also opens with a rendered flow):

<p align="center">
  <a href="research/structure-maps/README.md"><img src="assets/contribution-flows-en.svg" width="1000" alt="Contribution flow atlas: the argument path of each of the 20 structure maps condensed into 4–6 role-coloured steps and grouped by structural family, from artifact and empirical work to design, conceptual, critical, method, resource and review papers."></a>
</p>

Introductions share a small grammar but no template. In 75 coded introductions the gap came before the paper's response in all 38 single-coder cases containing both (and 93–95% under a blind second AI coder), and a contribution statement closed the introduction in 35/38 (89–91% under the second AI coder). Otherwise the 75 followed 59 distinct orders. What changes with the contribution is the preview: 69% of empirical introductions preview method or findings, but only 25% of systems introductions do; those name the system instead ([§5d](research/analysis-report.md#5d-introduction-move-order-across-75-analysis-notes), [§5e](research/analysis-report.md#5e-ai-to-ai-inter-coder-reliability-cohens-κ-across-spines-flows-and-introductions)).

<p align="center">
  <a href="research/analysis-report.md#5d-introduction-move-order-across-75-analysis-notes"><img src="assets/intro-anatomy-en.svg" width="1000" alt="Introduction anatomy: ten introduction moves placed by mean position with transitions between them, move prevalence by contribution group, and five coded introductions from a system, an experiment, a qualitative study, a review and a design paper."></a>
</p>

To compare your own manuscript's top-level outline with the twenty maps, run this from the cloned repository:

```sh
python3 scripts/compare_outline.py path/to/main.tex
```

It infers a role for each `\section` (and IEEE VGTC `\firstsection`) title, stops at `\appendix`, `\backmatter` or bibliography commands, lists the closest maps with their argument flow, and names where the order differs (`--roles` overrides the inferred roles; `--project-dir` handles nested root files). Treat a difference as a question to check against the map, not as an error. On 17 public arXiv sources of corpus papers and 38 unseen recent `cs.HC` manuscripts (39 with `--project-dir`), 2.5% and 7.0% (6.8% across 39) of section titles were left unrecognized, and inferred roles matched the single-analyst AI spine coding (`spines.json`) of the five mapped papers with sources; manuscripts with a plain Opening–Literature–Method–Findings–Discussion–Conclusion outline tie with several maps ([validation](docs/outline-validation.md)). You can also filter flows, section spines, coded introductions and all 128 notes offline in the bilingual [interactive atlas (`docs/atlas.html`)](docs/atlas.html).

<details>
<summary><strong>Four-stage structuring blueprint</strong></summary>

<p align="center">
  <a href="research/analysis-report.md#7-visual-paper-structuring-blueprint--conceptual-system-design"><img src="assets/paper-structuring-flow-en.svg" width="1000" alt="Schematic blueprint showing four stages from raw notes and isolated knowledge objects through a dependency gate and six conditional S01–S20 spine archetypes to four-level outlining and Swap Test / latex_audit verification."></a>
</p>

See the [visual blueprint and conceptual tool design](research/analysis-report.md#7-visual-paper-structuring-blueprint--conceptual-system-design) for how these four stages translate into schematic outlines (and could later inform a dedicated structuring canvas).

</details>

<details>
<summary><strong>What is inside the skill</strong></summary>

| File | Loaded when |
|---|---|
| [`SKILL.md`](skills/hci-academic-writing/SKILL.md) | Always: task routing and the evidence contract |
| [`routes/*.md`](skills/hci-academic-writing/references/routes/) | The paper's main claim is quantitative, qualitative, artifact, design, conceptual, method, resource, review or hybrid |
| [`architectures.md`](skills/hci-academic-writing/references/architectures.md) | Choosing or revising section and subsection order |
| [`sections.md`](skills/hci-academic-writing/references/sections.md), [`paragraphs.md`](skills/hci-academic-writing/references/paragraphs.md), [`prose-style.md`](skills/hci-academic-writing/references/prose-style.md) | Abstract, introduction, related work, discussion; paragraph flow; plain academic prose and anti-AI/Claude style |
| [`contribution-catalogue.md`](skills/hci-academic-writing/references/contribution-catalogue.md), [`sociotechnical.md`](skills/hci-academic-writing/references/sociotechnical.md) | Framing or changing what the paper claims |
| [`review-responses.md`](skills/hci-academic-writing/references/review-responses.md), [`word-budgets.md`](skills/hci-academic-writing/references/word-budgets.md) | Rebuttals and revisions; length planning and compression |
| [`korean-drafting.md`](skills/hci-academic-writing/references/korean-drafting.md) | Korean notes or Korean requests for English text |
| [`latex-workflow.md`](skills/hci-academic-writing/references/latex-workflow.md), [`scripts/latex_audit.py`](skills/hci-academic-writing/scripts/latex_audit.py) | Before and after editing files |

</details>

### Plain academic prose, without AI/Claude padding

Fluent AI drafts still trigger reviewer skepticism when padded with inflated vocabulary, Claude's essayistic tics (*"not merely X; it is Y"*, *"It is worth noting"*, *"The takeaway:"*, trailing `-ing` significance clauses) or dense nominalizations. [`prose-style.md`](skills/hci-academic-writing/references/prose-style.md) pairs empirical LLM-writing findings with plain-prose rewrites and move-by-move HCI phrasings, without turning style into a brittle word blacklist:

<p align="center">
  <a href="skills/hci-academic-writing/references/prose-style.md"><img src="skills/hci-academic-writing/references/figures/prose-craft-en.svg" width="1000" alt="Plain academic prose versus AI/Claude default style: five recurring patterns to catch, plain academic rewrites, and a five-step pre-delivery prose check."></a>
</p>

## What the guidance is based on

The repository contains **128 full-text analytical notes**: CHI 41, CSCW 25, UIST 18, DIS 21 and IUI 21, plus one COMPASS and one Findings of EMNLP paper, chosen to contrast forms of inquiry. **20 deeper structure maps** (`S01–S20`) trace section order, complete paragraph sequences and sentence-level flow across all 11 structural families; summaries of all twenty plus the quick architecture selector ship with the skill.

<p align="center">
  <a href="research/analysis-report.md"><img src="assets/corpus-landscape-en.svg" width="1000" alt="Corpus knowledge map: 128 analyzed papers across 8 writing routes and 7 venues, 20 deep structure maps spanning all 11 structural families, and top guardrail motifs."></a>
</p>

| Evidence | Where to inspect it |
|---|---|
| Paper selection, sources and notes | [Corpus](research/corpus.md) · [coverage audit](research/methodology/coverage-audit.md) |
| Hierarchy, paragraph roles and sentence flow | [Structure maps (`S01–S20`)](research/structure-maps/README.md) |
| Cross-paper interpretation | [Synthesis](research/synthesis.md) · [corpus index](skills/hci-academic-writing/references/corpus-index.md) |
| NLP & visual corpus analysis | [Analysis report](research/analysis-report.md) · [nlp-analysis.json](research/measurements/nlp-analysis.json): describes what the analysis notes emphasize, not norms of the source papers |
| Interactive explorer (offline HTML) | [Interactive atlas (`docs/atlas.html`)](docs/atlas.html): bilingual view of all 9 contribution guides, 20 flows, section spines, 75 introductions and 128 notes, plus a browser-local outline matcher |
| Introduction move order | [Move coding](research/structure-maps/intro-moves.json) · [move analysis](research/measurements/intro-moves.json): 75 notes, single-AI-analyst coding |
| Structure spines and skill evidence use | [Coded spines](research/structure-maps/spines.json) · [spine comparison](research/measurements/structure-spines.json) · [papers cited by the skill](research/measurements/evidence-usage.json) |
| AI-to-AI second-coder check (Cohen's κ) | [Blind second coder](research/structure-maps/second-coder.json) · [reliability report](research/measurements/intercoder-reliability.json): spines κ = 0.961, fixed flow nodes κ = 0.940 (end-to-end flow role presence κ = 0.574), intro move presence κ = 0.668 (AI-to-AI consistency, not human validation) |
| Length observations | [Measurements](research/measurements/README.md): 12 body/section examples across 4 protocols, 32 paragraphs in 14 papers |
| Decisions, docs and reviews | [Docs index](docs/README.md) · [active plan](docs/roadmap.md) · [review log](docs/review-log.md) |

This is a purposive teaching collection analyzed with AI assistance and reviewed during integration. It is not a representative sample, and it does not establish paragraph lengths or section ratios as norms.

What the corpus analyses add, with their limits ([report](research/analysis-report.md)):

- **Routes are distinguishable, unevenly.** A held-out analysis note's route can be recovered from its words with 76% balanced accuracy (65% after removing route-label words; chance 12.5%). Method notes are not separable, and resource notes are separable only through label words ([robustness checks](assets/robustness-checks-en.svg)).
- **Similarity maps carry a size effect.** Centroid similarity rises with route size (Spearman 0.79), so small routes look farther apart than they are.
- **Top-level headings hide the contrasts.** Six of the 20 maps collapse to the same Opening–Literature–Method–Findings–Discussion–Conclusion spine across different families; family does not predict the top-level spine (p = 0.33). The differences that matter sit at subsection and paragraph level ([coded spines](assets/structure-spines-en.svg)).
- **Introductions share a grammar, not an order.** The gap precedes the response in 38/38 primary-coded introductions (and >93% under a blind second AI coder across 75 shared and 125 eligible notes), while 75 introductions follow 59 orders; what varies with contribution type is whether method or findings are previewed ([introduction anatomy](assets/intro-anatomy-en.svg)).
- **AI-to-AI coding agrees on roles, less on condensation and screening.** An independent blind AI coder matched top-level section roles at κ = 0.961 (145/150; 4 of 5 differences in RtD) and fixed flow-step roles at κ = 0.940 (101/106), versus κ = 0.668 on introduction move presence and κ = 0.574 on end-to-end flow condensation; human inter-rater validation has not been performed ([§5e](research/analysis-report.md#5e-ai-to-ai-inter-coder-reliability-cohens-κ-across-spines-flows-and-introductions)).
- **The skill draws on 90 of 128 notes.** Artifact and qualitative notes are used least in proportion; verified-award and unverified papers are cited at nearly the same rate ([evidence use](assets/evidence-usage-en.svg)).

## What has been tested

| Layer | Current evidence |
|---|---|
| **Installer, LaTeX checker and outline comparison** | 43 automated tests: host-specific layouts, safe reinstall, include/citation/label checks, `HCI-TODO` reporting, `\section`/`\firstsection` role inference, `\backmatter` boundaries and map matching |
| **Automatic discovery (Claude Code)** | In one check per prompt with project settings enabled: selected for unnamed English and Korean HCI requests; not selected for an unrelated or a non-HCI paper request |
| **With vs. without the skill (Claude Code)** | On two drafting probes reused as regression checks (not held-out), both blinded model raters preferred the revised skill; unsupported details per output were 0–1 with the skill vs. 3–7 without. Scoped wording edits were comparable. One run per case ([report](tests/behavior/ab-report.md)) |
| **Selector & introduction probes (Antigravity live editing)** | On four new held-out probes testing `architectures.md` (`selector-rtd`, `selector-audit`) and `sections.md` (`intro-system`, `intro-empirical`), all 8 isolated Antigravity file edits passed `latex_audit.py` and scope checks; a blinded read-only rater preferred the skill on 4/4 cases (0–1 vs. 0–4 unsupported details; same-model-family rater caveat; [report](tests/behavior/ab-report.md#architecture-selector-and-introduction-guidance-probes--antigravity-live-run-2026-12-12)) |
| **Codex live editing & cross-host C–F reruns** | Codex live editing remains untested (used as blinded rater on the earlier round; 5-hour subscription limits prevented Claude Code and Codex execution on probes C–F) |

Details: [A/B and discovery report](tests/behavior/ab-report.md) · [file-edit checks](tests/behavior/README.md) · [prose-style probes](tests/behavior/prose-style-probes.md) · [semantic failure log](tests/behavior/semantic-report.md).

**Honest summary:** the skill does not make an agent infallible. In generative drafting, agents with and without the skill still introduced unsupported details. Read every change as the author before you submit.

## FAQ

<details>
<summary><strong>Will it write my paper for me?</strong></summary>

It drafts and revises text from material you supply: notes, results, transcripts, a draft. The skill instructs the agent never to invent studies, participants, quotations, statistics or citations, and to omit unknown facts or mark them as `HCI-TODO` comments. Instructions are not guarantees, so review the output for unsupported details.

</details>

<details>
<summary><strong>Does it find or check references?</strong></summary>

It does not search for literature. The checker reports citation keys missing from your `.bib`, not whether a source supports a claim. The skill tells the agent to keep existing citations attached to their claims and to verify new or changed claims against sources; author review is still needed.

</details>

<details>
<summary><strong>Do I need LaTeX or Overleaf?</strong></summary>

The skill is built for ACM LaTeX projects, and the checker reads `.tex` files. You can also paste a draft or notes into the conversation and ask for revised text.

</details>

<details>
<summary><strong>Which venues and paper types does it cover?</strong></summary>

Guidance and examples come from CHI, CSCW, UIST, DIS and IUI papers across systems, empirical, sociotechnical, research-through-design, conceptual, method, resource and review contributions. Always check the current call for papers for format rules.

</details>

<details>
<summary><strong>Does it work in Korean?</strong></summary>

You can write requests and notes in Korean. The agent drafts the manuscript text in English, keeps one English term per construct, and preserves the strength of Korean hedges such as `~로 보인다`. README: [한국어](README.ko.md).

</details>

## Roadmap

1. Expand remaining single-map families (participatory infrastructure `S09`, resource construction `S10`) and non-sequential mixed-methods hybrids.
2. Repeat the with/without comparison across hosts (including Claude Code and Codex reruns of probes C–F) with more cases and a human rater.
3. Test live file editing in Codex.
4. Harmonize across formats and expand beyond the 12 non-pooled body/section examples before giving stronger quantitative guidance.
5. Draw further contrasts from the 23 uncited artifact and qualitative notes.
6. Obtain human inter-rater validation for the spine, flow and introduction-move coding (currently checked only between two AI coders).

The [active plan](docs/roadmap.md) tracks these gates.

## Repository layout

Only `skills/hci-academic-writing/` is copied into your paper folder when you install the skill. Everything else documents the research corpus, reproducible analyses and test suite:

| Directory | Contents | Start here |
|---|---|---|
| `skills/hci-academic-writing/` | Self-contained agent skill (`SKILL.md`, 9 per-contribution `routes/*.md`, writing references, `latex_audit.py`) | [`SKILL.md`](skills/hci-academic-writing/SKILL.md) · [`routes/`](skills/hci-academic-writing/references/routes/) |
| `docs/` | Active user docs (`installation.md`, `outline-validation.md`, `roadmap.md`, `review-log.md`), interactive atlas, and historical `archive/` | [`docs/README.md`](docs/README.md) · [`atlas.html`](docs/atlas.html) |
| `research/` | Core reports (`analysis-report.md`, `synthesis.md`, `corpus.md`), `analyses/` (128), `structure-maps/` (20), `measurements/`, `methodology/`, `acquisition/` | [`research/README.md`](research/README.md) · [`analysis-report.md`](research/analysis-report.md) |
| `scripts/` | Pure-stdlib Python 3.9+ installer, `compare_outline.py`, NLP/reliability analyzers and figure/atlas generators | [`scripts/install_skill.py`](scripts/install_skill.py) · [`scripts/compare_outline.py`](scripts/compare_outline.py) |
| `tests/` | 43 automated unit tests (`install/`, `latex-audit/`, `outline-compare/`) plus behavioral A/B & discovery probes (`behavior/`) | [`tests/behavior/ab-report.md`](tests/behavior/ab-report.md) |
| `assets/` | Bilingual SVG diagrams, cover illustration and visual provenance | [`assets/README.md`](assets/README.md) |

Naming convention: only GitHub/skill entry files (`README.md`, `CONTRIBUTING.md`, `LICENSE`, `SKILL.md`) are uppercase; all other documents use `lowercase-kebab-case.md` (`P##-` / `S##-` prefixes for paper notes and structure maps).

## Contributing and license

Corrections, contrasting exemplars and real authoring failures are welcome; see the [contribution guidelines](CONTRIBUTING.md).

Original code and writing are [MIT licensed](LICENSE); linked papers keep their own rights. Source PDFs, private Zotero records and model transcripts are not distributed. [Visual provenance](assets/README.md) documents the cover, logo and diagrams.

Run these from the cloned HCI-Academic-Writing-Skills folder:

```sh
# Local checks
python3 -m unittest discover -s tests/install -v
python3 -m unittest discover -s tests/latex-audit -v
python3 -m unittest discover -s tests/outline-compare -v
python3 scripts/build_corpus_index.py --check
python3 scripts/analyze_corpus_nlp.py --check research/measurements/nlp-analysis.json
python3 scripts/analyze_structure_spines.py --check research/measurements/structure-spines.json
python3 scripts/analyze_evidence_usage.py --check research/measurements/evidence-usage.json
python3 scripts/assets/build_analysis_visuals.py --check
python3 scripts/assets/build_route_figures.py --check
python3 scripts/assets/build_guide_figures.py --check
python3 scripts/analyze_intro_moves.py --check research/measurements/intro-moves.json
python3 scripts/assets/build_flow_atlas.py --check
python3 scripts/assets/build_intro_anatomy.py --check
python3 scripts/analyze_intercoder_reliability.py --check research/measurements/intercoder-reliability.json
python3 scripts/assets/build_interactive_atlas.py --check
```
