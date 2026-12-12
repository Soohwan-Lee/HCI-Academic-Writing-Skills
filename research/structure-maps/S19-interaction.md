# S19 — Comparative multi-concept synthesis and constructive-power critique

Source: [P68 Interaction](../analyses/P68-interaction.md), CHI 2017 (award status unverified in `corpus.json`),
DOI `10.1145/3025453.3025765` (13 pages, main text pp. 1–10, references pp. 11–13).
Re-read full section hierarchy and inspected `pdftotext -raw` and `-layout` extractions
of pp. 1–10 on 2026-12-12. Contrasts with [S12 Social Transparency](S12-social-transparency.md)
within the conceptual/theoretical family.

## 1. Actual hierarchy and dependency

| Section | Subsections in source order | Argumentative output |
|---|---|---|
| INTRODUCTION, p. 1 | No subsections | Frames definitional ambiguity ("what is interaction?") and pivots from inventing an eighth definition to excavating concepts already embedded inside HCI theories |
| MISSING IN ACTION: DEFINITIONS OF INTERACTION, pp. 1–2 | `Folk Notions of Interaction`; `Ongoing Discussions`; `What Is Missing?` | Clears the deck: shows dictionary/folk usage and prior literature leave human–computer causality and design guidance under-specified |
| CONCEPTS OF INTERACTION IN HCI'S THEORIES, pp. 2–6 | Opening scope defense + Table 1; `Interaction as Dialogue`; `Interaction as Transmission (of Information)`; `Interaction as Tool Use`; `Interaction as Optimal Behavior`; `Interaction as Embodied Action`; `Interaction as Experience`; `Interaction as Control` | Synthesizes seven canonical views across uniform comparison facets before critiquing any single view |
| WHAT WORK DO THE CONCEPTS DO?, pp. 6–7 | `Drawing Boundaries Around Interaction`; `Vocabulary for Phenomena in Interaction`; `A Yard Stick for "Good Interaction"`; `Taking New Perspectives` | Demonstrates four scholarly jobs these concepts perform, moving taxonomy from historical summary to practical reasoning aid |
| CONSTRUING THE HUMAN-COMPUTER RELATIONSHIP, pp. 7–8 | Opening transmission-vs.-embodiment illustration + `Reasoning About Interaction According to Bunge` | Installs Bunge's philosophical determination typology as a neutral metalanguage to analyze causal assumptions evenly |
| THREE BLIND SPOTS IN CONCEPTS OF INTERACTION, pp. 8–9 | Three unheaded analytical critiques in prose (adaptation/learning over time, computational agency, environment beyond the interface including Norman critique) | Surfaces shared structural omissions across all seven traditions |
| UNDERSTANDING LIMITS OF CONSTRUCTIVE POWER, pp. 9–10 | Opening counterfactual/Fitts' Law decomposition + three construct classes + `A Dilemma for Concepts of Interaction` | Formalizes *constructive power* and exposes the core trade-off between high local determinacy and broad sensitizing scope |
| INTERACTION, REVISITED, p. 10 | No subsections | Closes the opening question without crowning a winner, urging propositions linking determination and boundary conditions |

Unlike [S12 Social Transparency](S12-social-transparency.md), which builds one conceptual
lens through three sequential historical/illustrative/theoretical movements, P68 compares
**seven rival conceptual traditions side by side**. Its dependency logic requires Table 1
upfront (`pp. 2–3`) so pages 3–6 read as parallel comparisons, followed by **pragmatic
utility** (`WHAT WORK DO THE CONCEPTS DO?`), then a **neutral metalanguage** (`Bunge`), and
only then **shared blind spots** and **constructive limits**. Putting critique before
pragmatic utility and a neutral yardstick would read as dismissal rather than conceptual
clarification.

## 2. Complete local maps: WHAT WORK DO THE CONCEPTS DO? and UNDERSTANDING LIMITS OF CONSTRUCTIVE POWER

### WHAT WORK DO THE CONCEPTS DO?, pp. 6–7

| Unit | Rhetorical job | Relation to previous / handoff |
|---|---|---|
| Intro ¶1 (p. 6) | Signals pivot from Table 1 descriptions to what the seven concepts actually do for researchers and the field | Follows `Interaction as Control`; opens utility audit |
| `Drawing Boundaries` ¶1 (p. 6) | Poses interface-only vs. non-computing praxis and time-span boundary questions anchored in Table 1 (`View of interaction`) | Frames the four empirical scope comparisons that follow |
| `Drawing Boundaries` ¶2 (p. 6) | Contrasts computer and human scope across views (`transmission` channel vs. `embodied` praxis) and critiques third-wave dismissal of narrower scopes | Moves from general questions to unit-of-analysis examples |
| `Drawing Boundaries` ¶3 (p. 6) | Contrasts whole-system coupling (`tool use`, `optimal behavior`) against uncoupled downstream outcomes (`interaction-as-experience`) | Sharpens boundary critique toward UX theory |
| `Drawing Boundaries` ¶4 (p. 6) | Compares timescales (seconds, unit tasks, longitudinal memories) and links timescale choices to expert vs. novice models | Closes scope dimension; hands off to phenomena vocabulary |
| `Vocabulary` ¶1 (pp. 6–7) | Argues concepts supply transferable reasoning apparatuses for HCI problem-solving rather than passive labels | Moves from boundary setting to analytical transfer |
| `Vocabulary` ¶2 (p. 7) | Grounds transferability via *mapping* and *feedback* extending from everyday artifacts to mid-air gestures and AR | Supplies concrete transfer evidence |
| `A Yard Stick` ¶1 (p. 7) | Shows concepts encode value-laden definitions of "good interaction" that invert metric interpretations (e.g., minimizing vs. backgrounding time) | Connects analytical vocabulary to hidden evaluation norms |
| `Taking New Perspectives` ¶1 (p. 7) | Rejects asking "which view is right?" in favor of switching lenses when empirical work hits an impasse | Reframing move from truth contest to pragmatic toolkit |
| `Taking New Perspectives` ¶2 (p. 7) | Runs a worked Electrical Muscle Stimulation (EMS) case, contrasting dominant channel-control metrics with unexplored tool-use and embodied social questions | Delivers concrete methodological payoff before Bunge shift |

### UNDERSTANDING LIMITS OF CONSTRUCTIVE POWER, pp. 9–10

1. **Intro ¶1 (`The observant reader...`, p. 9):** returns to Table 1's hitherto unexamined
   design-support column and frames why conceptual clarity matters for interactive
   construction rather than post-hoc description alone.
2. **Design-informing premise ¶2 (`To address this...`, p. 9):** defines "informing
   design" intuitively in terms of enabling designers to make choices under which users
   fare better.
3. **Constructive-power derivation ¶3 (`To then understand...`, p. 9):** introduces
   counterfactual reasoning, anchors it in Fitts' Law, and culminates in the three-part
   definition of *constructive power* (*scope, validity, practical relevance*).
4. **Criterion unpacking ¶4 (`Let us use Fitts' Law...`, p. 9):** tests Fitts' Law
   against each of the three criteria in turn, showing narrow scope (`D, W -> MT`),
   statistical validity, and conditional practical relevance.
5. **Class 1 ¶5 (`With this definition...` / `Design-agnostic constructs`, p. 9):** opens
   the three-way classification and characterizes post-hoc constructs (self-efficacy,
   hedonic/utilitarian experience) that supply measurement targets without design levers.
6. **Class 2 ¶6 (`Design-sensitizing constructs` + `We note...`, p. 9):** defines
   inspirational constructs (seamful interaction, direct manipulation) and situated
   "super-frameworks" that point to design opportunities without specifying feature mappings.
7. **Class 3 ¶7 (`Design-determining constructs`, pp. 9–10):** defines constructs (information
   foraging, color theory, EPIC) that link design choices to probable outcomes via
   statistical, structural, or teleological determination.
8. **`A Dilemma` ¶¶8–10 (p. 10):** formalizes the discipline-wide bind (*high determinacy
   + narrow scope* vs. *broad scope + low determinacy*), equates it to understanding vs.
   constructing, and concludes by urging cumulative theories comparable to civil
   engineering mechanics before transitioning to `INTERACTION, REVISITED`.

## 3. Sentence map — CONCEPTS OF INTERACTION ¶1 (explicit scope defense, p. 2)

Six sentences:
1. Reconcile prior definitional confusion with the paper's central recovery claim (mature
   concepts already reside inside major HCI theories).
2. State the section's empirical action and exact yield (extracting seven concepts from HCI
   literature).
3. Explain inclusion criteria (high citation count, conceptual diversity, textbook centrality)
   plus the principled addition of one statistical-determination outlier (*interaction-as-control*).
4. Disavow exhaustive historical coverage across all HCI theories.
5. Name five explicitly omitted domains (symbolic value, behavior change, neural systems,
   integration, collaboration).
6. Reassert indispensability despite gaps: any serious debate on interaction must engage these
   seven core views.

Flow: **reconciled pivot → extraction scope → transparent selection criteria (+ principled
outlier) → coverage disclaimer → named omissions → necessity warrant**. Naming omissions in
S5 prevents reviewers from mistaking selective coverage for oversight.

## 4. Sentence map — UNDERSTANDING LIMITS ¶3 (argument-last definition, p. 9)

Five sentences (`To then understand...`):
1. Bridge from "informing design" to the analytical mechanism needed (*counterfactual
   reasoning*).
2. Define counterfactual reasoning at an intuitive level (anticipating outcomes under
   speculated changes in conditions).
3. Spell out the conditional relation between altered conditions and expected process or
   outcome consequences.
4. Anchor the abstract schema in Fitts' Law (varying target distance `D` or width `W`
   reliably shifts pointing time).
5. Deliver the formal three-part definition at paragraph end: *constructive power* = the
   *scope, validity, and practical relevance* of permitted counterfactual links between
   conditions and events.

Flow: **mechanism bridge → intuitive definition → conditional form → concrete law exemplar →
formalized construct definition**. Placing the coined definition at S5 lets readers verify
each clause against Fitts' Law immediately instead of parsing an unmotivated abstraction first.

## 5. Contrast and conditional transfer

Within the conceptual/theoretical family (`S12` vs. `S19`), structure mirrors whether the
paper **develops one new concept** or **synthesizes and adjudicates multiple existing ones**:
- **S12 ([Social Transparency](S12-social-transparency.md)):** theoretical lineage →
  illustrative system → empirical interpretations → unified conceptual account.
- **S19 (P68):** folk-definition critique → comparative 7-view catalogue + upfront matrix →
  pragmatic utility → neutral meta-lens (`Bunge`) → shared blind spots → constructive-power
  dilemma.

Use P68's architecture for **comparative conceptual papers** trying to clarify entrenched
theoretical pluralism across subfields. Supply a unifying matrix early (`Table 1`), establish
what competing views help researchers do before enumerating their blind spots, introduce a
neutral analytical metalanguage when comparing incompatible traditions, and distinguish
explicitly between broad-scope sensitizing frameworks and narrow-scope design-determining
models rather than collapsing conceptual essays into literature reviews.
