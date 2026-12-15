<sub>**English** · [한국어](outline-validation.ko.md)</sub>

# Validation of `scripts/compare_outline.py` on real manuscripts

Run on 2026-12-12 against public arXiv LaTeX sources. Sources were downloaded to an outside-repository
scratch directory, extracted with Python's `tarfile` `data` filter, read only as text (never executed
or compiled) and not kept in the repository; the arXiv identifiers below let the run be repeated.
The main file was the largest `.tex` file containing both `\documentclass` and `\begin{document}`.

## Sets

- **Tuning set (17 manuscripts).** Every corpus paper with an arXiv source, plus two mapped papers
  found by arXiv title search: P01 2304.03442, P05 2405.04677, P06 2001.02478, P16 2108.04308,
  P51 2502.09362, P66 2504.09612, P67 2207.04171, P84 2003.03158, P91 2403.04760,
  P99 2410.15207, P100 2007.12841, P110 2603.00847, P115 2602.16853, P119 2101.04719,
  P125 2408.13166, P134 2403.06693, P135 2110.00169. (P89 2501.17099 offers only a PDF.)
  Five of these (S01, S03, S11, S12, S16) have single-analyst AI-coded spines in
  [spines.json](../research/structure-maps/spines.json). Of the other fifteen mapped papers, title
  search returned no match for seven (P43, P62, P111, P112, P121, P123, P129); searches for the
  remaining eight (P12, P44, P55, P68, P103, P122, P128, P132) failed under arXiv API rate limits
  and were not retried, so some of them may have sources.
- **Unseen set (39 manuscripts).** Recent primary-`cs.HC` submissions from the arXiv listing
  (offset 200), excluding PDF-only uploads: 2611.36961, 2611.37021, 2611.37484, 2611.37505,
  2611.38232, 2611.38380, 2611.38532, 2611.38626, 2611.38839, 2611.39021, 2611.39077,
  2611.39125, 2611.39152, 2611.39178, 2611.39219, 2611.39224, 2611.39295, 2611.39737,
  2611.39957, 2611.39986, 2611.40089, 2611.40252, 2611.40473, 2611.40523, 2611.40717,
  2611.41402, 2611.41597, 2611.41631, 2611.41806, 2612.00116, 2612.00233, 2612.00283,
  2612.00309, 2612.00474, 2612.00539, 2612.00736, 2612.00873, 2612.01143, 2612.01156.
  One manuscript (`2611.39986`) places `MAIN.tex` in a subfolder (`CHI2026-child/MAIN.tex`) while
  writing `\input{CHI2026-child/Writing/...}` relative to the archive root, so it produces zero
  headings under the default `tex.parent` root and all six `OLMFDC` headings when `--project-dir`
  points to the archive root. No independent human role coding exists for this set.

## Results

| Check | Initial | After Rev 1–2 | After Rev 3 (current) |
|---|---|---|---|
| Role agreement with single-analyst AI coding (`spines.json`), 5 mapped papers | 37/38 sections (1 unrecognized, 0 wrong) | 38/38 (in-sample) | 38/38 (in-sample) |
| Unrecognized titles, tuning set (121 sections) | 6.6% (8/121) | 2.5% (3/121) | 2.5% (3/121) |
| Unrecognized titles, unseen set (38 default-root manuscripts) | 17.3% (52/301) | 8.6% (23/266) | 7.0% (18/258); 6.8% (18/264) across all 39 with `--project-dir` |
| Own map at distance 0, 5 mapped papers | — | 5/5 | 5/5; alone at 0 for S01 and S03, shared with one other map for S12 and with five others for S11 and S16 |

Revisions, in order:

1. Keywords from the tuning set: *ideation, co-design, design process* (method); *related research,
   research site, context* (literature/background); *statistic* (findings); *scenario, walkthrough*
   (contribution object); escaped characters such as `\&` kept in titles.
2. From the unseen set (first pass): back-matter statements (AI-use disclosures, ethics statements,
   author contributions, funding, data availability, conflicts of interest) are skipped like
   acknowledgments, and sections after the first conclusion are treated as unlabeled appendices
   (with a warning).
3. From follow-up error audit on the unseen set:
   - **IEEE VGTC `\firstsection{Introduction}`:** the earlier parser matched only `\section`, silently
     dropping `Introduction` in all three VGTC/VIS manuscripts (`2611.37505`, `2611.40717`,
     `2612.00309`), including two of the ten spot-checked manuscripts below. `\firstsection` is now
     parsed alongside `\section`.
   - **Journal `\backmatter` and post-bibliography inline supplements:** `2611.37021` (Springer
     `sn-jnl` format: `Introduction` → `Results` → `Discussion` → `Materials and Methods`, with no
     `\section{Conclusion}`) follows `\backmatter` and `\bibliography{...}` with twelve inline
     Supplementary Information `\section`s (`S1–S12`), which the earlier parser treated as main-body
     sections (six unrecognized, plus `S1` "Conceptual basis for the evaluation dimensions" and `S2`
     "Study overview and estimand" misread as findings). Main-body scanning now stops at
     `\appendix`, `\backmatter`, `\begin{appendices}` and bibliography commands (`\bibliography{`,
     `\printbibliography`, `\begin{thebibliography}`).
   - **Method-setup headings and `--project-dir`:** setup phrases (`Study/Experimental/Evaluation`
     `design/setup/overview`, `estimand`), word-bounded `study`/`experiment` matching (avoiding
     substring hits such as "Studying the films..."), and bare `User Study` / `Experiments` headings
     immediately followed by `Results` / `Findings` (`2611.37484`, `2611.38232`, `2611.40252`,
     `2612.00873`) are now coded as method (`M`). Optional `--project-dir` resolves nested root files
     such as `2611.39986`. Because Revisions 2 and 3 came from inspecting the unseen set, the 7.0%
     (18/258) figure is an in-sample post-revision error rate, not a strictly held-out estimate.

The 18 remaining unrecognized titles in the unseen set are paper-specific system or benchmark names
(`RealityTrace`, `SCAPE`, `RECAL-Bench`, `PARSE`), descriptive or question-style headings
(`2611.41597`, `2612.00309`, `2612.00539`), and ambiguous single-noun headings (`Approach`,
`Platform`, `Applications`, `Process`, `Next Steps`). `--roles` exists for those.

**Spot check (10 unseen manuscripts, seed 7 on the 38 default-root manuscripts).** Sampled IDs:
`2611.40252`, `2611.39021`, `2611.41597`, `2611.37505`, `2611.38232`, `2611.38532`, `2611.40717`,
`2611.39957`, `2611.37021`, `2611.39295`.
- *What Rev 1–2 missed (correcting the earlier spot-check note):* two of the ten sampled papers
  (`2611.37505`, `2611.40717`) were missing their `\firstsection{Introduction}` heading entirely
  (previously unrecorded); `2611.37021` had eleven post-`\backmatter` Supplementary Information
  sections read as main-body headings (producing the two wrong `[F]` readings previously attributed
  to main-text method subsections); `2611.40252` and `2611.38232` coded pure study-setup `User Study`
  sections preceding `Results` as `[F]`; and `2611.41597` substring-matched "Studying..." as `[F]`.
- *After Rev 3:* one AI analyst re-checked all ten sampled outlines against their `.tex` hierarchies.
  All ten manuscripts recover their complete main-body section list (0 missing introductions), and
  every recognized title matches its section job (6 descriptive titles across `2611.41597` and
  `2611.37505` remain `?`).

## What this does and does not show

- Keyword role inference works on conventional HCI headings across ACM, IEEE VGTC and Springer
  journal templates once `\firstsection` and `\backmatter`/bibliography boundaries are respected. It
  remains weakest on descriptive, narrative or system-named headings, where `--roles` is needed.
- Matching against the maps inherits the spine limitation reported in
  [ANALYSIS-REPORT §5b](../research/analysis-report.md#5b-coded-section-spines-across-the-20-structure-maps):
  six maps share O-L-M-F-D-C, so for such manuscripts the nearest map is a tie and the useful
  comparison is the subsection and paragraph work inside each tied map.
- The 38/38 agreement figure rests on five papers whose reference spines in `spines.json` were coded
  by a single AI analyst (not human hand coding), and the spot check was likewise reviewed by an AI
  analyst; both are sanity checks, not human-validated accuracy estimates.
