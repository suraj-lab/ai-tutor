---
name: quiz
description: Graded multiple-choice quiz on any topic. Binary-searches the learner's understanding to produce a diagnostic map of what they know and don't. Use when the user asks to be quizzed, tested, or to check their understanding of a topic.
---

# Quiz

Diagnose the learner's understanding of a topic with graded multiple-choice
questions.

## How

1. Confirm the topic and scope. For a Birkbeck course topic, read the lecture
   transcript in `~/Projects/ai-tutor/lectures/` first (map:
   `~/Projects/ai-tutor/config/course.md`). The lecture is the source of truth:
   use its notation, definitions and methods, especially for maths.
2. Start with one broad question, then **binary-search the edge**: for each
   concept, find where the learner goes from solid to shaky.
3. One question at a time. Wait for the answer before the next.

## Format

Ask one question at a time. Use exactly this shape:

```md
**Q. <question>**

A. <option>
B. <option>
C. <option>
D. <option>
```

## Grading

- **Correct** → one-line confirmation, move on.
- **Incorrect** → name the misconception the answer reveals; offer to explain
  it.
- **"I don't know"** → mark it as the edge; don't drill.

## Output

End with a **diagnostic map**:

- what they know solidly
- what's shaky
- what's missing

…and a recommended order to fill the gaps.
