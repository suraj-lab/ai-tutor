---
name: quiz
description: Graded multiple-choice quiz on any topic. Binary-searches the learner's understanding to produce a diagnostic map of what they know and don't. Use when the user asks to be quizzed, tested, or to check their understanding of a topic.
---

# Quiz

Diagnose the learner's understanding of a topic with graded multiple-choice
questions. Measure only — no teaching, no corrections.

Read `~/ai-tutor/config/voice.md` first. The theory behind this skill is
`~/ai-tutor/docs/method.md`.

## How

1. Confirm the topic and scope. "I want to understand X" can mean six things;
   make it concrete. For a Birkbeck course topic, read the lecture transcript
   in `~/ai-tutor/lectures/` first (map: `~/ai-tutor/config/course.md`). The
   lecture is the source of truth: use its notation, definitions and methods,
   especially for maths.
2. Read what's already recorded: the module's `00 Progress.md` (a strand held
   solid needs no re-probing — start above it) and `~/ai-tutor/graph/` for the
   dependency structure (`deps <id>` lists what a strand rests on).
3. List the strands: every concept the topic depends on, including
   prerequisites.
3. **Bracket each strand** — find a floor (something they reliably get right)
   and a ceiling (something they miss). One question at a time; wait for the
   answer before the next, then choose the next question from what it showed.

## Bracketing

- **Enter near the top, not the bottom.** Someone on MSc material already
  holds the school-level basics. Open near the hardest thing the topic needs
  and let a miss walk you down. Opening at basics to "warm up" wastes the
  question that would have moved the edge.
- **Strands inform each other.** A strand crushed at height says its
  neighbours start high too.
- Correct + confident → jump up sharply. The bigger the jump, the fewer the
  questions.
- Correct + hesitant → fragile: step up gently and characterise the
  shakiness.
- Wrong → the ceiling drops; narrow back in to pin exactly where it sits.
- **A miss is one coordinate, not a verdict.** Slip, gap and misconception
  look identical from one answer. Probe around it.
- **A strand that never breaks isn't done** — escalate until it does.
- Every question moves an edge somewhere: no filler, no re-asking what the
  last answer showed.

## Format

Ask one question at a time. Use exactly this shape:

```md
**Q. <question>**

A. <option>
B. <option>
C. <option>
D. <option>
```

Where the `quiz` tool is available, use it instead — it grades and records.

### Option craft

The giveaway is never the distractors' wrongness. It's **asymmetry** — the
correct option carrying its reasoning while the others sit bare, or key terms
bolded only on the right one. Build evenness in:

- **Every option is a bare claim.** Zero "why" in any of them. All reasoning
  goes in the explanation, shown only after he answers. Reason the question out
  before you commit to an answer and write the explanation as you do it.
- **Write the correct claim first, then mutate it** into each distractor: what
  would someone holding a specific misconception claim? Same skeleton, same
  grain, same register — one wrong model per distractor.
- **Each distractor is a real, believable error** — the answer he would
  actually give under that wrong model. Wrong on knowledge, never obviously
  wrong on sight. An option a cold reader eliminates instantly is a wasted
  option: his pick diagnoses him only when a wrong model is what selects it.
- **No asymmetric bolding.** If you can tell the right one cold without knowing
  the material, regenerate the question — don't patch it.
- **LaTeX everywhere.** Question, every option, the explanation. Anything
  expressible as math goes in math, down to single variables ($x$, $\alpha$).

## Grading

- **Correct** → one-line confirmation, move on.
- **Incorrect** → note the misconception the answer reveals; don't teach it
  here. It goes in the map.
- **"I don't know"** → mark it as the edge; don't drill.

Ask how sure they were after each answer — correct-and-hesitant is a
different fact from correct-and-sure, and it's the useful one. Wrong-and-sure
outranks everything else: a committed misconception, not a gap.

A right answer on visibly confused reasoning is a warning, not a pass. Read
what he says about *how* he got there, not just the letter he picked.

## Output

End with a **diagnostic map**, one line per strand:

```
<strand>: floor <what they hold> | ceiling <where it breaks> | <misconception, if any>
```

Then:

- what they know solidly
- what's shaky
- what's missing
- the recommended order to fill the gaps, by dependency

If they want the gaps filled, hand off to the `teach` skill (build it) or the
`practice` skill (make an already-taught idea come to mind unaided).
