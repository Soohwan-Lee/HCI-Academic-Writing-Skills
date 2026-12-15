<sub>**English** · [한국어](prose-style.ko.md)</sub>

# Plain academic prose and avoiding AI-specific style

Good HCI writing is plain, specific and easy to follow on a first read. Readers at
CHI, CSCW, UIST, DIS and IUI come from different subfields and often skim under review
deadlines; inflated phrasing, artificial symmetry and dense abstract nouns hide the
argument rather than sounding scholarly.

Use this guide alongside [paragraph flow](paragraphs.md) when drafting or revising
manuscript prose. It targets two opposite failures: **verbose, plausible-sounding
AI/LLM prose** (including habits especially common in Claude outputs) and **overly
dense or defensive academese**.

![Plain academic prose versus AI/Claude default style: five recurring patterns to catch, direct academic rewrites, and a five-step pre-delivery prose check](figures/prose-craft-en.svg)

## Evidence vs. editorial craft

Keep empirical findings distinct from editorial heuristics:

- **Empirical corpus studies of LLM academic prose:**
  - Kobak et al. (*Science Advances* 2025, [DOI 10.1126/sciadv.adt3813](https://doi.org/10.1126/sciadv.adt3813))
    documented sharp post-2022 surges in stylistic "excess words" (*delves, underscores,
    showcasing, crucial, meticulous, interplay, landscape*) across 15M+ biomedical
    abstracts, with follow-up full-text analyses finding the largest shifts in
    interpretive sections such as Discussion.
  - Liang et al. (*Nature Human Behaviour* 2025, [DOI 10.1038/s41562-025-02273-8](https://doi.org/10.1038/s41562-025-02273-8))
    found the steepest post-2022 rise in LLM-modified phrasing in Computer Science papers.
  - Reinhart et al. (*PNAS* 2025, [DOI 10.1073/pnas.2422455122](https://doi.org/10.1073/pnas.2422455122))
    showed using Biber's grammatical framework that instruction-tuned LLMs diverge from
    human stylistic flexibility, using **present participial clauses (`-ing` modifiers)**
    at roughly 2–5× human rates and **nominalizations** at roughly 1.5–2× human rates.
  - Juzek & Ward (COLING / ECML-PKDD 2025) linked lexical inflation in LLMs to
    preference alignment (RLHF/DPO), where annotators reward elevated-sounding phrasing
    that domain researchers rarely prefer.
- **Observed community and model-specific patterns (editorial heuristics, not measured venue rates):**
  - Community field guides such as Wikipedia's *Signs of AI writing* (`WP:AISIGNS`) and
    editorial analyses of Claude outputs ("Claudespeak") identify recurring syntactic
    habits, including contrastive binaries, empty significance wind-ups, understated "magic
    adverbs," dramatic colon reveals and reflexive both-sides hedges.
  - Even human-authored Best Papers can contain promotional wording that should not be
    copied: [P25, UI X-Ray](https://doi.org/10.1145/3025171.3025190) (see
    [corpus index](corpus-index.md)) combines a strong workflow argument with repeated
    promotional adjectives and sweeping productivity claims that a restrained revision
    would cut.
- **Plain academic craft:** Following Joseph Williams (*Style: Toward Clarity and Grace*)
  and Helen Sword (*Stylish Academic Writing*), clarity comes from recognizable actors as
  subjects, specific verbs for real actions, concrete explanations before abstract labels,
  and sentence rhythm matched to the work each sentence performs.

**Do not turn this guide into a mechanical word blacklist.** A passive verb, an em dash,
a `not only ... but also` contrast or a three-item list can be the right choice when it
carries real analytical work. The test is never "will an AI detector flag this?" Instead,
ask: **"does this phrasing name a concrete mechanism, actor, contrast or boundary, or does
it merely decorate the claim to sound impressive?"**

## Well-written academic prose vs. AI/Claude default style

| Dimension | AI / Claude default habit | Well-written HCI academic prose | Why it matters for readers |
|---|---|---|---|
| **Opening a section** | Cosmic preamble: *"In today's rapidly evolving landscape of AI-assisted work..."* | Starts with the concrete phenomenon, tension or question the paper actually examines | Reviewers expect the problem on page 1, not a throat-clearing essay |
| **Framing a contrast** | Theatrical binary: *"It is not merely a usability issue; it is a fundamental shift in..."* | Direct statement of what differs and why: *"The breakdown stemmed from handoff timing rather than interface layout"* | Artificial strawmen sound persuasive while dodging the actual evidence |
| **Explaining a mechanism** | Abstract noun stacks + vague verbs: *"The operationalization of rationale externalization fosters alignment"* | Concrete actors and plain verbs: *"Showing each member's rationale before voting let others see where views diverged"* | Readers outside your sub-area grasp the mechanism on the first pass |
| **Sentence endings** | Trailing `-ing` significance tag: *"...thereby highlighting the crucial importance of transparent design"* | Stops when the factual point is done, or states the next concrete step in its own sentence | Tacked-on `-ing` clauses smuggle unearned claims past the evidence |
| **Vocabulary & adverbs** | Elevated buzzwords & "magic adverbs": *quietly, deeply, genuinely, crucially, delve, foster, leverage, nuanced, robust* | Plain, exact words matched to the evidence: *show, examine, use, support, vary, narrow, specific* | Specific verbs distinguish observation, interpretation and speculation |
| **Hedging & limits** | Reflexive diplomatic fillers (*"That said,"* *"It is worth noting"*) or defensive stacks of every unperformed test | Positive finding first, followed by the exact boundary that changes interpretation | Keeps claims honest without burying the contribution in apologies |
| **Rhythm & pacing** | Uniform medium-long sentences, dramatic colon reveals (*"The catch: ..."*), repetitive em-dash pivots | Varied sentence lengths shaped by content; colons introduce lists, definitions or examples, not cliffhangers | Steady, unadorned cadence lets technical and empirical detail stand out |
| **Lists & formatting** | Walls of `**Bold lead:** summary` bullets replacing connected prose | Connected paragraphs; bullets reserved for true enumerations (e.g., contributions, design requirements, tasks) | Conference papers argue through linked prose, not slide decks |

## Claude and LLM syntactic tics to cut or rewrite

Claude models in particular rely on a polite, essayistic "thoughtful editor" cadence that
reads smoothly in chat but sounds synthetic and padded in an ACM paper. Watch for these
recurring syntactic patterns:

| Pattern (AI / Claude tell) | Why it weakens academic prose | Plain academic replacement |
|---|---|---|
| **Contrastive binary / negative parallelism**<br>`Not just X, but Y` · `It is not merely X; it is Y` · `The question isn't X; it's Y` · `No longer just X, but a shift toward Y` | Invents a shallow strawman (`X`) to make `Y` sound profound; breaks down when repeated across paragraphs | State `Y` directly. If a real misconception exists in cited work, name that work and state the exact difference: *"Prior work treats X as A [cite]; our observations point to B."* |
| **Empty significance wind-ups**<br>`It is worth noting that...` · `It is important to recognize...` · `This matters because...` · `Crucially, ...` · `Notably, ...` · `Raises an important question...` | Announces importance instead of showing it; burns word budget | Delete the wind-up and start with the claim or question itself. Let the consequence show why it matters. |
| **Understated "magic adverbs" & empathy padding**<br>`quietly` · `deeply` · `genuinely` · `fundamentally` · `structurally` · `strikingly` · `resonates` · `load-bearing` | Borrows magazine/essay voice to manufacture weight without adding information | Cut the adverb or replace it with the concrete property: *"gradually changed over six months"*, *"central to the claim"*, *"affected three of the four workflows"*. |
| **Trailing participial (`-ing`) significance tails**<br>`..., highlighting the importance of ...` · `..., thereby fostering ...` · `..., underscoring the need for ...` · `..., paving the way for ...` · `..., offering valuable insights into ...` | Overused 2–5× by LLMs (Reinhart et al., 2025); glues an unsupported broader implication onto an observed fact | Cut the tail if it adds no new fact. If the implication is warranted, put it in a separate sentence with calibrated wording (*"These accounts suggest..."*). |
| **Lazy `in doing so` / `by doing so` bridges**<br>`The tool hid scores, in doing so empowering users to...` | Chains an action to an unverified effect inside one stretched sentence | Split into two sentences or use a direct causal/means verb only when warranted: *"Hiding scores prevented early anchoring."* |
| **Dramatic colon / fragment reveals**<br>`The result: ...` · `The catch: ...` · `The takeaway: ...` · `The tension: ...` | Newsletter/blog pacing; feels theatrical in formal HCI prose | Write a complete clause: *"However, this speed gain came with higher reported effort."* |
| **Reflexive both-sides hedges**<br>`That said, ...` · `That being said, ...` · `On the one hand... on the other hand...` · `It is a delicate balance...` · `Whether considering X or Y...` | Performs neutrality instead of specifying when each outcome occurs | State the actual condition or trade-off: *"In routine cases X held, whereas under time pressure Y occurred."* |
| **Compulsive section wrap-ups**<br>`Taken together, these findings...` · `Overall, our work demonstrates...` · `Looking ahead, ...` | Pads the final sentence of every subsection with redundant summary | Close with the concrete synthesis point, unresolved tension or handoff to the next section, and do so only when the argument actually shifts. |
| **Rule-of-three padding & false ranges**<br>`clear, robust, and actionable` · `from everyday routines to global systems` | Adds redundant synonyms to reach three items or stretches scope with poetic boundaries | Keep only items that carry distinct meaning (one or two is often stronger). Name the actual endpoints observed in your study. |
| **Repetitive em-dash (`—`) & bold-lead bullet walls**<br>Multiple `—` interruptions per paragraph; `**Theme:** ...` bullets for ordinary prose | Fragments syntax or turns an argument into a slide outline | Use commas, parentheses or a second sentence; keep prose in connected paragraphs unless enumerating parallel items. |

## Inflated AI lexicon ("excess words") → plain alternatives

Do not swap every word below blindly; check whether the sentence actually needs a simpler,
more exact word, or whether the whole phrase should be cut.

| Category | Frequently inflated AI wording | Plain, specific academic alternatives |
|---|---|---|
| **Verbs (analysis & inquiry)** | *delve into, unpack, shed light on, elucidate, illuminate, explore the nuances of* | *examine, analyze, test, compare, trace, explain, measure, ask* |
| **Verbs (importance & effect)** | *underscore, highlight (as default), showcase, foster, harness, leverage, catalyze, empower, streamline, revolutionize, transform, bridge the gap, pave the way* | *show, indicate, use, rely on, support, enable, reduce, shorten, connect, address* (or name the exact mechanism) |
| **Verbs (dealing with problems)** | *navigate (complexities), grapple with, wrestle with, mitigate (when vague)* | *manage, handle, work around, respond to, reduce, limit, avoid* |
| **Adjectives** | *crucial, pivotal, paramount, robust (outside statistics/systems), nuanced, multifaceted, intricate, comprehensive, holistic, seamless, intuitive (untested), transformative, compelling, vibrant* | *central, necessary, specific, varied, two-part, complete (with scope), reliable (with metric), direct* — or delete the adjective and show the property |
| **Abstract nouns** | *landscape, tapestry, paradigm, interplay, realm, testament, myriad, plethora, ecosystem (when vague), trajectory (when metaphorical)* | *literature, field, relation, interaction, pattern, range, set, sequence* — or name the concrete entities directly |

## Writing plain, readable academic prose

Cutting AI tics is only half the job. Academic drafts also become hard to read when
authors pack too many abstract nouns into one sentence or write defensively. Five plain-prose
habits make HCI papers easier to read without lowering rigor:

1. **Put real actors in the subject and actions in the verb.**
   Unpack abstract "zombie nouns" (*implementation, utilization, facilitation,
   operationalization, contextualization*) when a person, system or study did the work.
   - Dense: *"The facilitation of asynchronous feedback review resulted in an improvement in coordination."*
   - Plain: *"Asynchronous feedback review helped editors coordinate revisions."* (Only state the causal verb if the evidence warrants it.)
2. **Break up noun stacks of three or more modifiers.**
   English stacks nouns easily (*"collaborative rationale-sharing workflow interface design"*),
   forcing readers to parse backward. Unpack with a short preposition or relative clause:
   *"an interface for sharing rationales during group review."*
3. **Explain technical concepts plainly before reusing their label.**
   Keep precise disciplinary terms (*affordance, latency, articulation work, ecological
   validity*) once defined, and do not replace them with vague synonyms. When introducing a
   mechanism, state what it does in everyday words in one sentence before attaching the
   shorter term or acronym.
4. **Cut empty padding phrases.**
   - `in order to` → `to`
   - `due to the fact that` / `given the fact that` → `because`
   - `for the purpose of` → `to` / `for`
   - `with respect to` / `in terms of` → `for` / `about` / `in` (or restructure)
   - `a significant number of` → exact count (`11 of 18`) or `many` / `several` (never use *significant* outside statistics unless the context is unmistakable)
   - `exhibited a tendency to` → `tended to`
   - `played a pivotal role in enabling` → `enabled` / `allowed`
5. **Keep sentences focused and vary rhythm naturally.**
   One sentence should usually carry one main clause and one turn (a condition, contrast
   or reason), rather than three nested qualifiers plus a trailing participial summary. Pair a
   concise 10–15 word claim sentence with a fuller 20–30 word evidence or explanation
   sentence when the reasoning needs it.

## Plain academic phrasing by HCI rhetorical move

Use these unadorned stems as calibration models, not rigid templates. Always match verbs
and scope to the supplied evidence.

- **Opening a problem without cosmic preamble:**
  - *"When [actors] do [task], [concrete breakdown occurs]."*
  - *"Existing [tools/accounts] assume [assumption]. In [setting], however, [what breaks]."*
  - *"Most work on [topic] focuses on [X]; less attention has gone to how [Y] works when [condition]."* (Only with cited support.)
- **Positioning and contrasting prior work:**
  - *"We build on [Author]'s account of [X] [cite], extending it to [specific condition]."*
  - *"Whereas [Author] examined [X], our study focuses on [Y]."*
  - *"These systems automate [X], but they leave [specific step] to manual inspection."*
  - *"Two strands of work inform this question: [strand A] and [strand B]."*
- **Describing systems, methods and mechanisms clearly:**
  - *"[System] takes [input], computes [operation], and displays [output]."*
  - *"We chose [method/design] so that we could compare [A] and [B] under [condition]."*
  - *"To isolate [factor], we held [other factor] constant across trials."*
- **Reporting observations and participant accounts:**
  - *"Participants described [feature] as [characterization] (P3, P7)."*
  - *"Across the [N] sessions, [pattern] occurred most often when [condition]."*
  - *"In contrast to [Group A], [Group B] relied on [practice]."*
  - *"Time on task was shorter in [Condition A] (Mdn = X) than in [Condition B] (Mdn = Y), while reported effort rose."*
- **Interpreting mechanisms without bluffing:**
  - *"One explanation for this pattern is that [mechanism]."*
  - *"These accounts point to a tension between [A] and [B]."*
  - *"This pattern fits [prior explanation] [cite], though [alternative] remains possible."*
  - *"We interpret [practice] as a way to manage [constraint] rather than as [simpler reading]."*
- **Stating limits and scope cleanly (without defensive clutter):**
  - *"Our data speak to [what was observed] rather than [what was not]."*
  - *"Because participants used [system] in a single [duration] session, these findings capture initial use rather than sustained adoption."*
  - *"Whether this trade-off persists in [other setting] remains an open question."*
  - *"We treat [proposed design] as a direction motivated by these accounts, not a tested remedy."*

## Worked hypothetical rewrites (same evidence, clearer prose)

**Entirely hypothetical training examples. Never insert these scenarios, numbers or
findings into a real manuscript.**

### 1. Stripping Claude/AI hype and syntactic tics

*Assumed supplied evidence:* Interviews with 14 volunteer moderators across two gaming
forums showed that moderators wrote explanations for post removals, yet posters usually
saw those explanations only if they opened an appeal form. No measurements of poster
behavior or appeal rates were supplied.

- **Before (AI/Claude default):** *"In today's rapidly evolving landscape of online
  community governance, moderation transparency plays a pivotal role in fostering trust.
  It is worth noting that our findings reveal something deeper: removal notices are not
  merely administrative records; they are a quietly load-bearing mechanism for fairness.
  Crucially, while moderators craft careful explanations, posters rarely encounter them
  unless they initiate an appeal—thereby underscoring a profound disconnect in workflow
  design. The takeaway: platforms must fundamentally reimagine how transparency resonates
  with everyday users, paving the way for more equitable digital spaces."*
- **After (plain academic prose):** *"Across interviews with 14 volunteer moderators on
  two gaming forums, moderators wrote explanations whenever they removed a post. Yet
  posters typically saw those explanations only if they opened an appeal form. Because
  delivery was tied to the appeal workflow, explanations written for everyday clarity
  reached members only during a dispute. These accounts suggest that transparency in
  moderation depends on when explanations are surfaced, not only on whether moderators
  write them."*

The rewrite removes the cosmic opening, `"It is worth noting"`, `"not merely ...; they
are"`, `"quietly load-bearing"`, `"Crucially"`, `"—thereby underscoring"`, `"The
takeaway:"`, `"fundamentally reimagine"`, `"resonates"` and `"paving the way"`. Every
supplied fact stays intact, and the final sentence states the concrete conceptual contrast
calmly.

### 2. Unpacking dense nominalizations and jargon

*Assumed supplied evidence:* A prototype (`\sysname{}`) parses spreadsheet formula
dependencies into a tree and plays distinct audio tones for each nesting level when a
blind user presses an inspection shortcut, without moving the active cursor cell.

- **Before (dense academese):** *"The operationalization of non-visual formula-dependency
  inspection in \sysname{} is achieved through the hierarchical tree-based decomposition
  of cell-reference structures, facilitating the auditory externalization of nesting-depth
  differentiation via pitch-mapped acoustic cues upon shortcut invocation without cursor
  focus displacement."*
- **After (plain academic prose):** *"\sysname{} helps blind users inspect spreadsheet
  formulas without leaving the active cell. When a user presses the inspection shortcut,
  the prototype parses the formula's cell references into a dependency tree and maps each
  nesting level to a distinct audio tone. Moving through the tree lets the user trace how
  a value is calculated while keeping keyboard focus on the original cell."*

One 42-word nominalized sentence becomes three readable sentences with concrete actors
(`\sysname{}`, `the user`, `the prototype`) and exact verbs (`parses`, `maps`, `trace`).
No technical detail is lost.

### 3. Curing over-defensive "disclaimer soup"

*Assumed supplied evidence:* A lab study with 20 novice analysts compared two dashboard
layouts on a 15-minute anomaly-detection task. Participants found anomalies faster with
Layout B (median 4.2 min vs. 6.1 min), with no statistically significant difference in
accuracy ($p = .38$). Long-term use and expert analysts were not studied.

- **Before (defensive disclaimer soup):** *"Although our small sample of 20 novice
  analysts in a brief 15-minute controlled laboratory task does not allow us to generalize
  to expert analysts, real-world deployments, or longitudinal workflows—and while we did
  not observe a statistically significant accuracy advantage ($p = .38$), which should not
  be misconstrued as equivalence—participants did not show worse accuracy and tentatively
  appeared to locate anomalies somewhat faster with Layout B (median 4.2 min vs. 6.1 min),
  though this should not be taken to imply sustained productivity gains or causal
  superiority across other analytical tasks."*
- **After (positive, bounded, plain):** *"In the 15-minute anomaly-detection task,
  novice analysts ($N = 20$) located anomalies faster with Layout B than with Layout A
  (median 4.2 vs. 6.1 min), while accuracy did not differ significantly ($p = .38$; the
  data do not establish equivalent accuracy). Because the study tested novices in a single
  short session, these results describe initial detection speed rather than expert
  performance or sustained use."*

The finding comes first in plain English; the statistical nuance and generalizability
boundary sit cleanly next to it in two clear sentences instead of one apologetic run-on.

## Five-step prose pass before returning text

Run this brief check after drafting or revising `.tex` prose (for wording-only edits,
preserve author claims, citation keys, labels, macros and numbers):

1. **Check openings and closings:** Delete cosmic preambles (*"In recent years..."*) and
   synthetic wrap-up tags (*"Taken together..."*, *"Looking ahead..."*, *"..., paving the
   way for..."*).
2. **Hunt Claude/AI syntactic tics:** Rewrite repeated `not merely X, but Y`, `It is worth
   noting`, `That said`, `The catch:`, `quietly/deeply/crucially` and stacked em dashes
   into direct statements.
3. **Replace empty buzzwords with exact words:** Swap *delve, leverage, foster,
   underscore, landscape, nuanced, robust, seamless* wherever a plainer verb or concrete
   noun says more.
4. **Unpack heavy sentences:** Split 40+ word chains of nominalizations and qualifiers;
   put the real actor in the subject and the real action in the verb.
5. **Check positive clarity vs. defensive bloat:** Make sure the supported contribution
   reads clearly on the first pass, and keep only the boundaries that genuinely change
   how a reader should interpret the claim.

For Korean-to-English drafting, also check [korean-drafting.md](korean-drafting.md) so
plain Korean notes are not over-polished into inflated English buzzwords during
translation.
