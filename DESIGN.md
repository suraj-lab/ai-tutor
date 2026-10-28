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
| Obsidian UI | `~/Documents/Obsidian Vault/` + `notes/template.md` | ✅ vault present |

## Where this diverges from upstream

`amosblomqvist/learnharness` no longer looks like this repo. It is now a
signed desktop app (Electron + Next.js, AGPL-3.0, v0.3.9) with its own agent
runtime — it replaces Pi rather than extending it — a BYOK stack over 30+
providers, and a local JSON/JSONL store with a knowledge graph of
propositions and reasoning chains.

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

**Deliberately not ported:**

- The **knowledge graph** (propositions, reasoning chains, extraction). It is
  their answer to carrying knowledge across sessions; ours is the Obsidian
  vault plus `00 Progress.md`, and `rg` over the vault covers most of the
  querying. Building an extractor is weeks of work for a marginal gain.
- Their `skills/learnharness/` skill — it is a read-only reader for the app's
  data folder, which we don't have.
- Dictation, background jobs, demo builder, PDF/visual subagents beyond
  `diagram`.
- **A confidence field in `quiz.ts`.** Their UI has one; a second modal after
  every question fights the one-step-at-a-time pacing. The teach and quiz
  skills ask in prose instead — in-session calibration works, only
  `/quiz-stats` misses it.

## What's deliberately skipped

- **A Kimi model switch.** Left to you — your `deepseek-v4-pro` default works;
  stronger models teach better. Pin a model in the agent frontmatter to force
  it for the `diagram`/`diagram-check` sub-agents.
- **Per-topic quiz scores.** `quiz.ts` logs one global history file. Split it
  per-topic only if you want stats scoped to each learning note.
