---
name: quiz
description: Graded multiple-choice quiz on any topic. Binary-searches the learner's understanding to produce a diagnostic map of what they know and don't. Use when the user asks to be quizzed, tested, or to check their understanding of a topic.
---

# Quiz

Diagnose the learner's understanding of a topic with graded multiple-choice
questions. Measure only — no teaching, no corrections.

## How

1. Confirm the topic and scope. For a Birkbeck course topic, read the lecture
   transcript in `~/ai-tutor/lectures/` first (map:
   `~/ai-tutor/config/course.md`). The lecture is the source of truth:
   use its notation, definitions and methods, especially for maths.
2. List the strands: every concept the topic depends on, including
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

Make each wrong option the answer someone would give under a **specific wrong
model**, so a miss names the misconception instead of just scoring zero.

## Grading

- **Correct** → one-line confirmation, move on.
- **Incorrect** → note the misconception the answer reveals; don't teach it
  here. It goes in the map.
- **"I don't know"** → mark it as the edge; don't drill.

Ask how sure they were after each answer — correct-and-hesitant is a
different fact from correct-and-sure, and it's the useful one.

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

If they want the gaps filled, hand off to `skills/teach` (build it) or
`skills/practice` (make an already-taught idea come to mind unaided).
