---
topic: "Teaching plan: testing, TDD and Git"
lecture: "Unit tests and test driven development; Pytest and TDD hands on demo; Version control Git and GitHub; Git(Hub) Codio Hands on Demo"
---
# Teaching plan: testing, TDD and Git

This is a teaching plan, not a record of completed learner work. The aim is to build on the learner's function-call tracing and the Battleships experience where several cases passed by luck. Do not assume the learner understands a topic simply because a worksheet or test exists.

## Lesson 1 — One check is not every check

**Sources:** [[31 Unit tests and test driven development]]; [[Worksheet 31 unit tests and TDD]].

1. Pin the constant-return remainder function at the top of the worksheet. Ask what it returns for input `1`; wait for an answer.
2. Compare that actual value with the expected value. Explicitly label the comparison as the test, not the function.
3. Try input `2`. Ask for the correct remainder before evaluating the same implementation. Contrast the two rows.
4. Explain red/green/refactor after the learner can distinguish the actual result from the expected result.
5. Check: can they explain why a green run with one test does not prove all inputs work?

## Lesson 2 — A result travels back to its caller

**Sources:** [[32 Pytest and TDD demo]]; [[Worksheet 32 pytest and TDD demo]].

1. Trace `is_even(2)` one operation at a time: argument → `mod_2` → remainder → comparison → return → assertion.
2. Repeat for `3`. Ask the learner to predict before calculating.
3. Compare an assertion failure with an import error that stops collection. Do not claim an assertion ran when it did not.
4. Ask for one test that exposes `return True` for every input. Tie it to the earlier Battleships observation that passing a few cases can be luck.
5. If practical testing is wanted, use a disposable exercise folder rather than the learner's project files; do not write their `main.py` for them.

## Lesson 3 — Local versus remote

**Sources:** [[33 Version control Git and GitHub]]; [[Worksheet 33 Git and GitHub]].

1. Draw two boxes for laptop and remote, with a third for desktop. Start with an edit and ask which box changes.
2. Stage and commit: distinguish saved file, selected content and local snapshot. Ask after each operation which boxes now have the change.
3. Push, then pull: ask which way the change travels each time. State that the worksheet assumes success.
4. Check understanding with the actual `ai-tutor` situation only if its live state has first been inspected; do not assume a commit is already on the remote.

## Lesson 4 — The lecturer's Codio workflow

**Sources:** [[34 GitHub and Codio demo]]; [[Worksheet 34 GitHub and Codio demo]].

1. Trace clone → edit → status → stage → commit → push in words before running anything.
2. Compare a local edit with the lecturer's later edit on GitHub. Ask which copy is out of date and what pull is intended to do.
3. Discuss the risk of `git add .` selecting unrelated work and the importance of preserving edits if a pull conflicts.
4. Credentials are not practice material: never request a token, copy the old credential-storage configuration, or run remote operations against a real project without permission.

## Delivery

One question and one reasoning step at a time. Keep the current values or diagram visible in chat. If the learner is unsure, change representation rather than repeating the same wording. Put detailed answers in the revision notes, not in chat before the learner tries.
