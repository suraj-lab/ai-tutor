---
topic: "Principles of Programming: pytest and TDD demonstration"
lecture: "Pytest and TDD hands on demo_default.mp4, 00:00:00–00:09:16"
source: "lectures/BUCI063H7/Pytest and TDD hands on demo_default.txt (local automatic transcription); selected video frames"
---
# Pytest and TDD demo

**The question:** What does the test-first cycle look like for two real Python functions?
**The answer:** Write small checks, run them against placeholder functions, improve the functions, and add checks with different inputs.

> [!tip] The one idea
> Follow one value from the test into the function and the result back out before deciding whether the assertion passes.

Builds on [[31 Unit tests and test driven development]], [[05 Functions]] and [[03 Conditions]]. Lesson: [[Worksheet 32 pytest and TDD demo]].

**Source:** [local automatic transcription](../../../lectures/BUCI063H7/Pytest%20and%20TDD%20hands%20on%20demo_default.txt). This recording has no embedded captions. The transcript has repeated or missing speech around 00:07–00:08; selected frames were checked for code. Times below are approximate where transcript cues are 30 seconds long. The recording remains in Downloads.

## Part 1 — What are we testing? (00:00:00–00:01:00)

The lecturer's module `my_math.py` contains two functions:

| Function | Intended result | Example |
|---|---|---|
| `mod_2` | Remainder after division by 2. | `mod_2(1)` returns `1`. |
| `is_even` | Whether its argument is even. | `is_even(2)` returns `True`. |

The test comes first in the TDD approach. A **remainder** is what is left after whole-number division: `5 % 2` is `1`, while `4 % 2` is `0`.

## Part 2 — Two first tests (00:01:00–00:03:30)

The lecturer creates `test_mymath.py`. The following reproduces the two checks visible in the demonstration:

```python
from my_math import *
import pytest

def test_mod_2():
    assert mod_2(1) == 1

def test_is_even():
    assert is_even(2) == True
```

| Piece | Job |
|---|---|
| `from my_math import *` | Bring the module's names into the test file, as the lecturer does. |
| `test_mod_2` | A test function, not the function under test. |
| `mod_2(1)` | Call the actual function using `1`. |
| `== 1` | Compare its returned value with the expected value. |
| `assert` | Fail this check if the comparison is false. |

> [!note] Not from the lecture: import clarification
> The `import pytest` line is part of the lecturer's file, but these particular plain `assert` statements do not require it.

## Part 3 — Make the failure visible (00:03:30–00:05:30)

A placeholder, or **stub**, can return a syntactically valid value without yet doing the right job. If `mod_2` returns `0` for every input, `mod_2(1)` returns `0`; the expected value is `1`, so the first assertion fails. The displayed report shows the actual and expected values and identifies the failing test. A placeholder returning `False` for `is_even` also fails its check of `2`.

```text
test input 1 → mod_2 → actual 0
                         ↓
                    0 == 1 → False → failure
```

The demonstrated command is `pytest test_mymath.py`. It runs the selected file's tests in the lecturer's environment. A missing import or an error collecting tests is not the same thing as a completed assertion that evaluates to false.

## Part 4 — Make the current tests pass (00:05:30–00:07:00)

The lecturer replaces the stubs with remainder and evenness logic, reusing the first function in the second. In the same spirit:

```python
def mod_2(n):
    return n % 2

def is_even(n):
    return mod_2(n) == 0
```

Trace `is_even(2)`: `mod_2(2)` returns `0`; `0 == 0` is `True`; the test compares that with `True`. The two original tests now pass.

> [!note] Not from the lecture: example spelling
> This implementation uses the same operations and function names as the demonstration, but the parameter name is simplified rather than claimed as a verbatim transcription of the displayed code.

## Part 5 — Add variety, then repeat (00:07:00–00:09:16)

The lecturer adds more tests after the first two pass and advises producing diverse cases. A check of `mod_2(10) == 0` is visible on screen. Another useful test is:

```python
def test_is_even_odd_input():
    assert is_even(3) == False
```

That check distinguishes `return True` from an implementation that handles this odd input. If a new test fails, investigate and revise the implementation, then run the tests again. The incomplete automatic transcript does not reliably preserve every extra case, so they are not presented as a complete list of the lecturer's tests.

> [!warning] Common slips
> - `test_mod_2` runs the check; `mod_2` is the code being checked.
> - `is_even(2) == True` compares a Boolean result, not the remainder itself.
> - A constant return value can pass one test by luck; add a case expected to produce a different result.
> - Test failures and import/collection errors need different investigation.

## Practice

1. What should `mod_2(1)` return?
> [!success]- Answer
> `1`, because dividing 1 by 2 leaves remainder 1.

2. What should `mod_2(10)` return?
> [!success]- Answer
> `0`, because 10 divides evenly by 2.

3. What should `is_even(3)` return?
> [!success]- Answer
> `False`, because 3 has remainder 1 when divided by 2.

4. In `assert mod_2(1) == 1`, what is the test input?
> [!success]- Answer
> `1` inside the call is the input; the other `1` is the expected result.

5. If `mod_2` always returns `0`, which of the original two checks of `mod_2(1)` and `is_even(2)` fails?
> [!success]- Answer
> The first fails (`0 != 1`); if `is_even` checks `mod_2(n) == 0`, the second passes.

6. What does `pytest test_mymath.py` ask pytest to run?
> [!success]- Answer
> The discoverable tests in that named file.

7. Why is a missing `my_math` module different from `assert 0 == 1`?
> [!success]- Answer
> The import prevents the tests from being collected; the assertion compares values after a test starts.

8. What happens to `is_even(2)` in the Part 4 implementation?
> [!success]- Answer
> `mod_2(2)` returns `0`; `0 == 0` returns `True`.

9. Give a test that exposes an `is_even` function which always returns `True`.
> [!success]- Answer
> `assert is_even(3) == False`: 3 is odd, so constant `True` fails.

10. What should you do after adding a check that fails?
> [!success]- Answer
> Investigate both expected and actual results, revise the code if needed, and rerun the checks.

## Next

Practise the trace in [[Worksheet 32 pytest and TDD demo]], then continue to [[33 Version control Git and GitHub]].
