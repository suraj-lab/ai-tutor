# Design

How Eero Alvar's AI learning system maps onto *this* Pi harness.

## The philosophy (from the video)

Standard learning is **many-to-many**: one outlet teaches many students, one
student learns from many outlets. Both directions are inefficient.

- **One outlet → many:** an explanation aimed at everyone is optimal for no
  one. Optimal teaching works exactly at the edge of one learner's current
  understanding.
- **One student → many outlets:** switching styles/notations/interfaces costs
  effort, and — deeper — an unfamiliar source earns no *trust*, so the brain
  hedges and won't fully internalize. (Same explanation in a 3Blue1Brown
  video vs. a random X post: you learn it better from the familiar source.)

The fix: **one teacher, one student.** A teacher isn't one source — it
*aggregates* all sources through one interface. With AI, trust isn't built
over time, it's **engineered**: verify facts so the learner never has to
doubt the system.

Two resulting principles:

1. **Optimized teaching** — path from current → goal understanding, minimal
   wasted steps.
2. **Optimized allocation of mental effort** — concentrate all struggle into
   the material; the system absorbs logistics (planning, ordering, finding
   resources, fact-checking).

Don't remove difficulty. Remove everything that isn't the difficulty.

## The three phases

| Phase | Purpose | Mechanic |
|-------|---------|----------|
| **Probe** | Map exact current understanding | Graded MCQs, binary-searching the edge of every dependency |
| **Plan** | Reason out the full teaching arc | Fact-check sub-agents, then a **Mermaid** dependency graph (forces the AI to reason, not wing it) |
| **Teach** | Deliver the arc | One node at a time, periodic quizzes, SVG visuals via sub-agents |

Why the Mermaid graph is mandatory: it's the only way to stop the AI from
hand-waving. It must *show* the whole path before it can teach it.

Why periodic quizzes: (a) stops the learner gaslighting themselves into
"understood it", (b) keeps the system calibrated, (c) applying the material
is what locks it in.

## Component map → this Pi install

| Video component | Here | Status |
|-----------------|------|--------|
| `teach` skill | `skills/teach/SKILL.md` | **built** (this project) |
| quiz tool (stateful, graded) | `extensions/quiz.ts` | **built** (this project) |
| quiz tool (standalone skill) | `skills/quiz/SKILL.md` | **built** (this project) |
| MD log extension | `~/.pi/agent/extensions/md-link.ts` | ✅ already installed |
| visual sub-agents (generate + verify) | `agents/diagram.md` + `agents/diagram-check.md` | **built** (this project) |
| fact-checking sub-agents | built-in `researcher` | ✅ already available |
| LaTeX rendering | native in Pi | ✅ |
| Mermaid rendering | Pi (recent releases) + Obsidian fallback | ✅ |
| learning philosophy config | `config/learning-philosophy.md` | **built** (this project) |
| theory layer | `docs/method.md` | **built** — ported 2026-10-31 |
| voice | `config/voice.md` | **built** — ported 2026-10-31 |
| proposition graph | `graph/` + `scripts/graph.mjs` | **built** — structure only |
| Obsidian UI | `~/Documents/Obsidian Vault/Learning/` + `template.md` | ✅ vault present |

## Where this diverges from upstream

`amosblomqvist/learnharness` no longer looks like this repo. It is now a
signed desktop app (Electron + Next.js, AGPL-3.0, **v0.4.0**, released
2026-10-29) with its own agent runtime — it replaces Pi rather than extending
it — a BYOK stack over 30+ providers, and a local JSON/JSONL store with a
knowledge graph of propositions and reasoning chains. v0.4.0 added folder
imports, source deletion with graph cleanup and notes extraction — all app-side,
nothing we consume.

We stay Pi-native on purpose. Upstream's app would replace the parts that are
actually ours: lecture transcripts as the source of truth, the Birkbeck course
map, Obsidian as the record, `codio-solutions/`.

**Ported from their teacher/prober/practice prompts** (text only, no code):

- Principle i — unconditional truths first — and Principle ii — "how could I
  have discovered this?", with the reason facts fail to stick (the hedge).
- The **predict → teach → check** cycle, predictions posed open and ungraded
  before the step.
- The quality bar for a check: answerable from the session, application over
  recall, each wrong option the answer under a specific wrong model.
- Probe **brackets** — enter near the top, strands inform each other, a miss
  is a coordinate not a verdict.
- **Practice as its own mode** (`skills/practice/`), with the inactivity
  constraint, recall → discrimination → composition, interleaving, and the
  R0–R5 hint ladder.

**Round 2, 2026-10-31** — read their v0.4.0 prompt set against ours and took
only what was genuinely absent:

- `docs/method.md` — their `docs/teaching-methodology.md` is the canonical
  theory their prompts compress. We had no equivalent, so our skills had no
  higher authority to be wrong against. Their two-knowledge-states framing,
  the click, foundations-vs-derivation, the two optimizations (effort
  proportion, minimal tree), and the six demands on the implementation are all
  in it; the GUI-specific sections (live DAG window, `nodeId` position
  semantics, button-gated checks, percentage confidence) are not.
- **The plan is a hypothesis** — their doctrine that the map is a guess about
  the learner, that their expressed understanding outranks it, that rewriting
  mid-lesson is normal, and that a detour gets repaired one verified step at a
  time rather than "covered" in a wall of text. Ours only said "present the
  plan, wait for approval", which reads as: the plan is fixed once approved.
- **Audit the roots** — is this foundational node an unconditional truth *for
  him*, or a disguised theorem that derives from something simpler? Ours
  confirmed the foundation with the learner but never audited what we'd chosen
  to treat as foundational.
- **The minimal tree** as an explicit pruning rule: nothing held re-taught,
  nothing off the path taught however interesting.
- **Mid-lesson re-bracketing** — if an answer leaves the edge unclear, bracket
  again before choosing the next step, instead of guessing.
- **Option craft** — bare claims with no reasoning in them, correct claim
  written first and mutated into each distractor, no asymmetric bolding,
  regenerate if a cold reader can spot the answer. Ours had only "each wrong
  option is the answer under a specific wrong model".
- **`config/voice.md`** — their delete-the-defaults list (no praise, no
  agreement bias, no performed profundity, no false precision, no moralising).
  Referenced from all three skills rather than copied into each.
- **What practice is not** — not an exam, not a teaching session, not search
  training — plus the parse/search/run/recover cost model (decision points per
  minute), schema induction as the reason variety is not optional, and the
  reverse / probe-the-premises demand templates.

**Deliberately not ported:**

- The **knowledge graph as they ship it** — extraction pipeline, proposition
  ids threaded through every tool, graph UI. What we took instead is the
  structure-only core: `graph/` (JSONL) with `add`, `list` and `deps`, written
  by the teach skill at the end of a strand. No extractor (weeks of work for a
  gain `rg` mostly covers), no status in the graph (that stays in
  `00 Progress.md`, or the two records drift), no ids in the quiz tool.
- Their `skills/learnharness/` skill — it is a read-only reader for the app's
  data folder, which we don't have.
- Dictation, background jobs, demo builder, PDF/visual subagents beyond
  `diagram`.
- **A confidence field in `quiz.ts`.** Their UI has one; a second modal after
  every question fights the one-step-at-a-time pacing. The teach and quiz
  skills ask in prose instead — in-session calibration works, only
  `/quiz-stats` misses it. Their `shared/25-confidence.md` did sharpen the
  reading (wrong + sure is a committed misconception and outranks the queue),
  and that one line was taken.

## What's deliberately skipped

- **A Kimi model switch.** Left to you — your `deepseek-v4-pro` default works;
  stronger models teach better. Pin a model in the agent frontmatter to force
  it for the `diagram`/`diagram-check` sub-agents.
- **Per-topic quiz scores.** `quiz.ts` logs one global history file. Split it
  per-topic only if you want stats scoped to each learning note.
