# Validation of `scripts/compare_outline.py` on real manuscripts

Run on 2026-12-12 against public arXiv LaTeX sources. Sources were downloaded to a scratch
directory, extracted with Python's `tarfile` data filter, read only as text and not kept in the
repository; the arXiv identifiers below let the run be repeated. The main file was the largest
`.tex` file containing both `\documentclass` and `\begin{document}`.

## Sets

- **Tuning set (17 manuscripts).** Every corpus paper with an arXiv source, plus two mapped papers
  found by arXiv title search: P01 2304.03442, P05 2405.04677, P06 2001.02478, P16 2108.04308,
  P51 2502.09362, P66 2504.09612, P67 2207.04171, P84 2003.03158, P91 2403.04760,
  P99 2410.15207, P100 2007.12841, P110 2603.00847, P115 2602.16853, P119 2101.04719,
  P125 2408.13166, P134 2403.06693, P135 2110.00169. (P89 2501.17099 offers only a PDF.)
  Five of these (S01, S03, S11, S12, S16) have hand-coded spines in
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
  One produced no `\section` headings. No hand coding exists for this set.

## Results

| Check | Before revision | After revision |
|---|---|---|
| Role agreement with hand coding, 5 mapped papers | 37/38 sections (1 unrecognized, 0 wrong) | 38/38 (in-sample: the set informed the revision) |
| Unrecognized titles, tuning set (121 sections) | 6.6% | 2.5% |
| Unrecognized titles, unseen set | 17.3% (52/301) | 8.6% (23/266) |
| Own map at distance 0, 5 mapped papers | — | 5/5; alone at 0 for S01 and S03, shared with one other map for S12 and with five others for S11 and S16 |

Revisions, in order:

1. Keywords from the tuning set: *ideation, co-design, design process* (method); *related research,
   research site, context* (literature/background); *statistic* (findings); *scenario, walkthrough*
   (contribution object); escaped characters such as `\&` kept in titles.
2. From the unseen set: back-matter statements (AI-use disclosures, ethics statements, author
   contributions, funding, data availability, conflicts of interest) are skipped like
   acknowledgments, and sections after the first conclusion are treated as unlabeled appendices
   (with a warning). Because these came from inspecting the unseen set, its 8.6% is not a clean
   held-out figure.

The remaining unrecognized titles in the unseen set are mostly paper-specific names (system or
benchmark names, question-style headings). `--roles` exists for those.

**Spot check.** One analyst reviewed the inferred roles of ten randomly chosen unseen manuscripts
(seed 7). Apart from unrecognized titles and appendix sections later removed by revision 2, two
roles were judged wrong, both in a journal-style psychology paper whose method subsections
("Conceptual basis for the evaluation", "Study overview and estimand") were read as findings.

## What this does and does not show

- Keyword role inference works on conventional HCI headings. It is weakest on descriptive or
  question-style headings and on journal formats that place Methods after Discussion.
- Matching against the maps inherits the spine limitation reported in
  [ANALYSIS-REPORT §5b](../research/ANALYSIS-REPORT.md#5b-coded-section-spines-across-the-20-structure-maps):
  six maps share O-L-M-F-D-C, so for such manuscripts the nearest map is a tie and the useful
  comparison is the subsection and paragraph work inside each tied map.
- The agreement figure rests on five papers coded by one analyst; it is a sanity check, not an
  accuracy estimate.
