---
topic: "Principles of Programming: unit tests and test-driven development"
lecture: "Unit tests and test driven development_default.mp4, 00:00:01–00:21:09"
source: "lectures/BUCI063H7/Unit tests and test driven development_default.txt (embedded captions)"
---
# Unit tests and test-driven development

**The question:** How can we check that a function does what it is supposed to do, and use those checks to guide writing it?
**The answer:** Compare a function's actual result with an expected result; in test-driven development, write a test before the code that makes it pass.

> [!tip] The one idea
> A passing test means **this particular check passed**. It does not mean every possible input has been checked.

Builds on [[05 Functions]], [[03 Conditions]] and [[29 Modules and exceptions]]. Lesson: [[Worksheet 31 unit tests and TDD]]. Next recording: [[32 Pytest and TDD demo]].

**Source:** [timestamped captions](../../../lectures/BUCI063H7/Unit%20tests%20and%20test%20driven%20development_default.txt). The recording is audio with captions, not slides. Captions are automatic and misrecognise technical terms. Examples below are smaller adaptations of the lecture's ideas.

## Part 1 — Why test? (00:00:01–00:02:39)

Programs can contain mistakes even when their individual lines look reasonable. The lecturer uses a space-mission example to illustrate a mismatch in the units expected by two pieces of code. The useful question is not just “does this part work?” but also “does the next part interpret its result the same way?”

> [!note] Not from the lecture: historical precision
> The actual Mars Climate Orbiter failure involved a mismatch between imperial and metric units of impulse, not simply a distance in inches versus metres. The lecture's version is a teaching illustration, not a reliable account of the incident.

For a simple analogue, if one function returns `100` centimetres and another interprets that number as metres, both may run without an error while the combined result is wrong.

## Part 2 — Different sizes of test (00:02:39–00:05:10)

| Kind            | What it asks                                                        | Small example                                                            |
| --------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| **Unit**        | Does one small piece, such as a function, give the expected result? | Does `add(3, 5)` return `8`?                                             |
| **Integration** | Do pieces work together as expected?                                | Does a caller interpret the unit returned by another function correctly? |
| **Acceptance**  | Does the system meet the user's needs?                              | Can a user complete the task they wanted the system to support?          |
| **Regression**  | Has a previously working behaviour broken after a change?           | Run an old passing check again after editing the function.               |

The module focuses on **unit tests**, especially functions that return values. The lecture's distinction is useful: a failed test points to a problem worth investigating, but a test itself can also contain an incorrect expectation.

> [!note] Not from the lecture: precision
> Regression tests are normally run after changes to catch previously working behaviour breaking; merely running a program over time does not by itself make a test a regression test.

## Part 3 — Input, actual result, expected result (00:05:10–00:09:34)

A **test case** supplies an input and checks the result against an expectation. `assert` checks a condition: if it is false, Python raises an `AssertionError`.

```python
def add(a, b):
    return a + b

def test_addition():
    assert add(3, 5) == 8
```

| Role | Here |
|---|---|
| Input | `3` and `5` |
| Actual result | The value returned by `add(3, 5)` |
| Expected result | `8` |
| Check | `actual == expected` |

The lecture's test-file convention uses a filename beginning `test_` and functions beginning `test_`; the file imports the code being tested (00:06:11–00:08:32). `pytest` finds and runs matching tests. An `assert` must describe what should be true, not just call a function.

> [!note] Not from the lecture: discovery precision
> These prefixes are the convention shown in class, not the only names pytest can discover. Running a plain `assert` does not itself require importing pytest; `pytest.approx` does.

## Part 4 — Floating-point results (00:10:19–00:12:50)

A **float** stores an approximation of many decimal values. A calculation that is mathematically `0.3` may not be represented exactly as `0.3`. The lecture recommends comparing approximately rather than relying on exact equality for such results.

```python
import pytest

assert 0.1 + 0.2 == pytest.approx(0.3)
```

This passes. The lecture also describes testing whether the absolute difference is smaller than a chosen threshold: `abs(actual - expected) < 0.001`. Which tolerance is appropriate depends on the problem.

## Part 5 — Test first, then improve (00:13:42–00:19:28)

**Test-driven development (TDD)** is a way of guiding development with tests. The lecturer contrasts finishing a large implementation and testing it later with repeatedly writing checks and improving a small piece.

```text
write a small test → run it and see it fail → change code → run tests
                                      ↑                       ↓
                             add another test ← clean up when green
```

Example: first expect a remainder of `1` for input `1`; a stub returning `0` fails. Change the function so it returns `1 % 2`; that test passes. Add a different input so the test suite checks more than one example.

| Word | Meaning |
|---|---|
| **Red** | At least one current test fails. |
| **Green** | All current tests pass. |
| **Refactor** | Improve the code's structure while keeping the intended behaviour; rerun the checks. |
| **Stub** | A minimal placeholder implementation, often not yet correct, that lets work start (00:20:30). |

> [!warning] Common slips
> - A green result is not proof that all inputs work: a function that always returns `1` passes `mod_2(1) == 1`.
> - A failing test needs investigation: check both the implementation and the expected value.
> - `=` assigns; `==` compares. Don't replace the comparison inside an assertion with assignment.
> - Float results may need an appropriate approximate comparison; don't pick a tolerance without thinking about the task.

## Practice

1. What is a unit test?
> [!success]- Answer
> A check of one small piece, such as a function, against an expected behaviour.

2. Which test considers whether two pieces work together?
> [!success]- Answer
> Integration: it checks their interaction.

3. If `add(3, 5)` returns `7`, does `assert add(3, 5) == 8` pass?
> [!success]- Answer
> No: `7 == 8` is false.

4. In that check, what is the expected result?
> [!success]- Answer
> `8`: it is the value on the right of the comparison.

5. What does a green test run tell you?
> [!success]- Answer
> All tests in that run passed, not that all possible inputs were checked.

6. Why can a constant `return 1` fool a test of `mod_2(1)`?
> [!success]- Answer
> It returns the expected value for that one input even though it fails for an even input.

7. What stage follows getting the current checks green in the lecture's cycle?
> [!success]- Answer
> Refactor: clean up the implementation and keep checking its behaviour.

8. Why use `pytest.approx(0.3)` for `0.1 + 0.2`?
> [!success]- Answer
> Floating-point representation can make the calculated result slightly different from `0.3`.

9. Write an assertion checking that `mod_2(4)` returns `0`.
> [!success]- Answer
> `assert mod_2(4) == 0` checks the actual result against the expected remainder.

10. A previously passing check fails after a change. What kind of problem might it reveal?
> [!success]- Answer
> A regression: an existing behaviour may have been broken by the change.

## Next

Follow the lecturer's actual demonstration in [[32 Pytest and TDD demo]], or practise with [[Worksheet 31 unit tests and TDD]].
