# Visual identity

`logo.svg` is original code-authored vector artwork: three evidence paths join a
manuscript page. It uses charcoal/teal, warm paper and muted vermilion. It is not
an ACM or conference mark. The SVG includes an accessible title and description.

`editorial-cover.png` is an AI-generated decorative cover created on 2026-10-30
using the built-in OpenAI image-generation tool, fresh-image mode with an opaque
background. It was visually inspected at full width. It is not a scientific figure,
data visualization or depiction of actual study evidence. No third-party reference
image was supplied. Exact generation prompt:

> Create a refined editorial illustration for the README cover of an open-source academic writing toolkit called HCI Academic Writing Skills. Wide landscape composition, sophisticated academic journal visual identity. Off-white archival paper background, charcoal ink, restrained deep teal and muted vermilion accents. A beautifully composed abstract arrangement of manuscript pages: some have fine typographic rule-like lines, others show small branching argument diagrams, a miniature human interaction schematic, annotations and linking threads. The visual metaphor is diverse research evidence becoming a coherent scholarly argument. Precise geometry combined with subtle printed-paper texture, generous whitespace, professional understated design, no futuristic robots, no circuit-brain imagery, no gradients, no glossy 3D. Do not render any readable text, letters, numbers, labels, publisher logos or fake charts. This is a decorative editorial cover, not a scientific data figure. Make the composition work at GitHub README width.

## README explanation diagrams

`writing-levels-en.svg` and `writing-levels-ko.svg` are original, code-authored
vector diagrams showing how the skill separates a paper's contribution from
method, topic, venue and format before connecting section, subsection, paragraph
and sentence planning in a stepped cascade. Their `-mobile.svg` counterparts
arrange the same anchor and cascade vertically for narrow screens. They are
instructional diagrams, not measured results or source-paper figures. Each has an
accessible title/description; README images also have alt text. The fixed
paper/teal/vermilion palette remains legible against light and dark page
backgrounds.

Regenerate all four diagrams with the standard-library-only script:

```sh
python3 scripts/assets/build_readme_diagrams.py
```

The original cover is retained unchanged as the sole decorative illustration.
The additional diagram explains the workflow; it does not imply four mandatory
sections or sentence-count rules. Header badges use Shields.io for descriptive
skill, Python-version and license labels, not CI status or endorsement claims.

## Workflow diagram

`workflow-en.svg`, `workflow-ko.svg` and their `-mobile.svg` counterparts are
original, code-authored vector diagrams of a session: the author supplies material,
the agent routes by contribution, edits `.tex` files with unknowns left as
`HCI-TODO` comments, `latex_audit.py --todos` lists what remains, and the author
reviews every claim. They were drafted by Codex (`gpt-6-astra`) on 2026-11-03 at the
maintainer's request, then inspected in headless Chrome at desktop and mobile widths.
They contain no measured results. Regenerate with:

```sh
python3 scripts/assets/build_workflow_diagram.py
```

## Corpus and NLP analysis figures

Fourteen archival-palette analytical SVGs live alongside the overview diagrams:

| Asset | Scope & source | Replay check |
|---|---|---|
| `corpus-landscape-en.svg`, `corpus-landscape-ko.svg` | 128-paper route × venue composition, 11-family `S01–S20` coverage, top guardrail motifs (`research/measurements/nlp-analysis.json`) | `python3 scripts/assets/build_analysis_visuals.py --check` |
| `rhetorical-map-en.svg` | 2D classical MDS projection + 8×8 sublinear TF-IDF cosine matrix across writing routes | `python3 scripts/assets/build_analysis_visuals.py --check` |
| `route-distinctive-terms-en.svg` | Monroe Informative Dirichlet Log-Odds distinctive terms (`DF >= 3`, `route DF >= 2`) | `python3 scripts/assets/build_analysis_visuals.py --check` |
| `section-profiles-en.svg` | Non-pooled 6-role body allocations across 12 papers grouped by Protocols A–D | `python3 scripts/assets/build_analysis_visuals.py --check` |
| `paper-structuring-flow-en.svg`, `paper-structuring-flow-ko.svg` | 4-stage schematic structuring blueprint from intake & dependency gate through six `S01–S20` spine archetypes to Swap Test & `latex_audit.py --todos` verification | `python3 scripts/assets/build_analysis_visuals.py --check` |
| `robustness-checks-en.svg` | Leave-one-out route recovery with/without route-label words against a permutation baseline, route-size effects on centroid similarity, and label-ablated log-odds retention | `python3 scripts/assets/build_analysis_visuals.py --check` |
| `structure-spines-en.svg` | Top-level sections of `S01–S20` coded by functional role, distance to a plain O-L-M-F-D-C spine, nearest maps and a family permutation test (`research/measurements/structure-spines.json`) | `python3 scripts/analyze_structure_spines.py --check research/measurements/structure-spines.json` and `python3 scripts/assets/build_analysis_visuals.py --check` |
| `evidence-usage-en.svg` | Share of the 128 analysis notes cited by the skill files per route, most-cited papers and never-cited notes (`research/measurements/evidence-usage.json`) | `python3 scripts/analyze_evidence_usage.py --check research/measurements/evidence-usage.json` and `python3 scripts/assets/build_analysis_visuals.py --check` |
| `contribution-flows-en.svg`, `contribution-flows-ko.svg` | Argument path of each `S01–S20` map condensed into 4–6 role-coloured steps, grouped by structural family (`research/structure-maps/flows.json`, built by `scripts/assets/build_flow_atlas.py`, which also writes each map's Mermaid block) | `python3 scripts/assets/build_flow_atlas.py --check` |
| `intro-anatomy-en.svg`, `intro-anatomy-ko.svg` | Introduction move order in 75 analysis notes: move transitions placed by mean position, move prevalence by contribution group with permutation flags, and five coded introductions (`research/measurements/intro-moves.json`) | `python3 scripts/assets/build_intro_anatomy.py --check` |

All fourteen figures are deterministic code-authored outputs built by
`scripts/assets/build_analysis_visuals.py`, `scripts/assets/build_flow_atlas.py` and
`scripts/assets/build_intro_anatomy.py` (reading [nlp-analysis.json](../research/measurements/nlp-analysis.json)
for data panels), retain explicit sample/archive disclaimers, avoid pooling distinct
extraction protocols, and were inspected via rendered PNG previews in headless Chrome at
native viewBox dimensions on 2026-12-12.
