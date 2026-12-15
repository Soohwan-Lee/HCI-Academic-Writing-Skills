<sub>**English** · [한국어](README.ko.md)</sub>

# Visual identity and figures

Every diagram in this repository is original, code-authored SVG built with the
Python standard library. No figure reproduces a source paper's figure, and none
is a template: they are reading aids for the guides and the analysis.

## Logo and cover

`logo.svg` is original code-authored vector artwork: three evidence paths join a
manuscript page. It uses charcoal/teal, warm paper and muted vermilion. It is not
an ACM or conference mark. The SVG includes an accessible title and description.

`editorial-cover.png` is an AI-generated decorative cover created on 2026-10-30
using the built-in OpenAI image-generation tool, fresh-image mode with an opaque
background. It was visually inspected at full width. It is not a scientific figure,
data visualization or depiction of actual study evidence. No third-party reference
image was supplied. Exact generation prompt:

> Create a refined editorial illustration for the README cover of an open-source academic writing toolkit called HCI Academic Writing Skills. Wide landscape composition, sophisticated academic journal visual identity. Off-white archival paper background, charcoal ink, restrained deep teal and muted vermilion accents. A beautifully composed abstract arrangement of manuscript pages: some have fine typographic rule-like lines, others show small branching argument diagrams, a miniature human interaction schematic, annotations and linking threads. The visual metaphor is diverse research evidence becoming a coherent scholarly argument. Precise geometry combined with subtle printed-paper texture, generous whitespace, professional understated design, no futuristic robots, no circuit-brain imagery, no gradients, no glossy 3D. Do not render any readable text, letters, numbers, labels, publisher logos or fake charts. This is a decorative editorial cover, not a scientific data figure. Make the composition work at GitHub README width.

## Shared design system

[`scripts/assets/design.py`](../scripts/assets/design.py) holds the tokens and
primitives every figure uses, so the README diagrams, the contribution-guide
figures and the analysis figures read as one family:

- **Canvas:** a soft slate background with a faint dot grid and two low-opacity
  colour glows; white cards with hairline borders and soft shadows.
- **Type:** Inter / Pretendard / Segoe UI / Apple SD Gothic Neo / Malgun Gothic /
  Noto Sans KR fallbacks; an eyebrow chip, a bold title and a muted subtitle on
  every figure.
- **Functional-role colours,** identical in every figure that codes sections:
  Opening slate, Literature sky, Method teal, Artifact/concept indigo, Findings
  amber, Discussion pink (Conclusion neutral grey).
- **Route colours** for the nine contribution guides (artifact indigo,
  quantitative sky, qualitative teal, design orange, conceptual violet, method
  emerald, resource gold, review pink, hybrid slate).
- **Locales:** figure text lives in per-locale string tables (`{"en": ..., "ko": ...}`)
  and files end in `-en.svg` / `-ko.svg`. Adding a language means adding one table
  per builder; layout code does not change.

Each SVG carries a localized `<title>` and `<desc>`; README images also have alt text.

## Figure inventory

| Figures (each `-en` and `-ko`) | What it shows | Built by |
|---|---|---|
| `workflow` (+ `-mobile`) | A session: you supply material → agent + skill route by contribution → `.tex` edits with `% HCI-TODO` → `latex_audit.py --todos` → author review | `build_workflow_diagram.py` |
| `writing-levels` (+ `-mobile`) | Separate the contribution from method, topic, venue and format, then plan section, subsection, paragraph and sentence together | `build_readme_diagrams.py` |
| `skills/…/references/figures/route-chooser` | Start from what becomes new for readers, then open one of nine contribution guides | `build_route_figures.py` |
| `skills/…/references/figures/<route>-arc` | Argument arc for each guide: working contract, 4–6 stages with the reader's question and what to deliver, arc variants, a caution | `build_route_figures.py` |
| `skills/…/references/figures/<route>-ledger` | Claim–evidence ledger for each guide: evidence type → claim it can carry → trap to avoid, plus a rule of thumb | `build_route_figures.py` |
| `skills/…/references/figures/section-matrix` | Contribution × section map: how opening, literature, core development, evidence and discussion shift across eight HCI contributions | `build_guide_figures.py` |
| `skills/…/references/figures/section-essentials` | Section-by-section essentials: reader question, must-deliver ingredients and common traps for abstract through discussion | `build_guide_figures.py` |
| `skills/…/references/figures/prose-craft` | Plain academic prose vs. AI/Claude default style: five patterns to catch, direct academic rewrites and a five-step prose pass | `build_guide_figures.py` |
| `contribution-flows` | Argument path of each `S01–S20` map in 4–6 role-coloured steps, grouped by structural family (`research/structure-maps/flows.json`; also writes each map's Mermaid block) | `build_flow_atlas.py` |
| `intro-anatomy` | Introduction move order in 75 analysis notes: transitions by mean position, prevalence by contribution group with permutation flags, five coded introductions (`research/measurements/intro-moves.json`) | `build_intro_anatomy.py` |
| `corpus-landscape` | 128-paper route × venue composition, 11-family `S01–S20` coverage, top guardrail motifs | `build_analysis_visuals.py` |
| `rhetorical-map` | 2D classical MDS projection + 8×8 sublinear TF-IDF cosine matrix across routes | `build_analysis_visuals.py` |
| `route-distinctive-terms` | Monroe informative-Dirichlet log-odds distinctive terms (`DF >= 3`, `route DF >= 2`) | `build_analysis_visuals.py` |
| `section-profiles` | Non-pooled 6-role body allocations across 12 papers grouped by Protocols A–D | `build_analysis_visuals.py` |
| `paper-structuring-flow` | Four-stage structuring blueprint: intake, dependency gate, six conditional spine archetypes, four-level outline and verification | `build_analysis_visuals.py` |
| `robustness-checks` | Leave-one-out route recovery with/without label words vs. a permutation baseline, route-size effects, label-ablated log-odds retention | `build_analysis_visuals.py` |
| `structure-spines` | Top-level sections of `S01–S20` coded by role, distance to a plain O-L-M-F-D-C spine, nearest maps, family permutation test | `build_analysis_visuals.py` |
| `evidence-usage` | Share of the 128 analysis notes cited by the skill per route, most-cited papers and never-cited notes | `build_analysis_visuals.py` |

The guide figures live inside the skill bundle so that guide links stay
self-contained after installation. Data figures read
[`nlp-analysis.json`](../research/measurements/nlp-analysis.json) and the other
measurement files, keep explicit sample/archive disclaimers, and never pool
distinct extraction protocols. The route figures are editorial distillations of
the guides (`scripts/assets/route_figures/<route>.json`), not measured results.

## Regenerate and check

```sh
python3 scripts/assets/build_workflow_diagram.py
python3 scripts/assets/build_readme_diagrams.py
python3 scripts/assets/build_route_figures.py      # --check to verify
python3 scripts/assets/build_guide_figures.py      # --check to verify
python3 scripts/assets/build_flow_atlas.py         # --check to verify
python3 scripts/assets/build_intro_anatomy.py      # --check to verify
python3 scripts/assets/build_analysis_visuals.py   # --check to verify
python3 scripts/assets/build_interactive_atlas.py  # --check to verify (docs/atlas.html)
```

All figures were redrawn on 2026-12-15 and inspected as PNG renders in headless
Chrome at native viewBox size, in both languages. Header badges in the READMEs use
Shields.io for descriptive skill, test-count, Python-version and license labels,
not CI status or endorsement claims.
