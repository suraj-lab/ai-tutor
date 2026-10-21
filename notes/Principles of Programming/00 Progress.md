# Principles of Programming (BUCI063H7), progress log

**Lectures:** `~/Projects/ai-tutor/lectures/BUCI063H7/` (Python; transcripts beside the videos)
**Exercises:** Codio Parsons problems (drag and drop; indentation matters; no `??` left in)
**How the notes work:** each lecture note has the lecture's timestamps, a worked example under each idea, common slips, and practice questions with a click-to-reveal answer.

## Lecture notes
| # | Note | Lecture | Notes written | Practised with the tutor |
|---|---|---|---|---|
| 01 | [[01 Simple data types]] | Topic 1: types, arithmetic, Boolean expressions | ✅ | 🟡 `and` / `or` needed a worked example |
| 02 | [[02 Variables, assignment, input and output]] | Topic 1 | ✅ | ❌ not started |
| 03 | [[03 Conditions]] | Topic 1: `if`, `elif`, `else` | ✅ | ❌ not started |
| 04 | [[04 Loops]] | Topic 2: `while`, `for`, `range` | ✅ | 🟡 `range` with a negative step missed once, then right |
| 05 | [[05 Functions]] | Topic 2 | ✅ | ❌ not started |
| 06 | [[06 Objects, methods and mutation]] | Topic 3.1 | ✅ | ✅ refreshed |
| 07 | [[07 Lists and sets]] | Topic 3.2 | ✅ | ✅ refreshed |
| 08 | [[08 Dictionaries, tuples and strings]] | Topic 3.3 | ✅ | 🟡 tuple check (`t[0] = 5` vs `t[1].append(4)`) not answered by me yet |

## Codio problems
| # | Problem | Status |
|---|---|---|
| 09 | [[09 Codio - rev]] | ✅ all three implementations accepted. Edge cases `[]` and `[9]` checked in Python. |
| 10 | [[10 Codio - cross_check]] | 🟡 first implementation: fix the indentation. Second implementation: the `and` blank was worked out together. Not yet re-submitted in Codio. |
| 11 | [[11 Codio - restricted_included]] | 🟡 worked out together (`set()` placement, `el not in`). Not yet submitted in Codio. |
| 12 | [[12 Codio - Sort some sums]] | ✅ the lecturer's solution (nested loops, `int(a) + int(b) == 10`) is written up and explained line by line. 🟡 Not yet typed and run by you in Codio. |
| 13 | [[13 Codio - Seat allocation]] | ✅ solved with the tutor: your final program (`d[name] = passenger`, `print("\n".join(d.values()))`) gives the expected output on the example and edge cases. 🟡 Not yet submitted in Codio. |

## Weak spots so far
**From the Python lectures and earlier Codio problems**
- `range(start, stop, step)` with a negative step: the stop is never included.
- `and` vs `or` in a condition.
- Where `return True` goes: **after** the loop.
- Whether a variable is created **before** the loop (`lst1 = []`, `s = set()`, `d = dict()`).
- `append`, `sort`, `add` return `None`: don't assign them.

**From [[13 Codio - Seat allocation]]** (see the table in that note)
- **Quotes on text:** `END` vs `"END"` (no quotes means a variable name).
- **Brackets:** `split(-1)` vs `words[-1]`, and `dict{}` vs `{}`. `( )` holds arguments, `[ ]` an index or key, `{ }` makes a dict or set.
- **Storing a value you read:** a bare `input()` throws it away. Write `passenger = input()`.
- **List or dictionary?** Ask: does a repeat **add** or **replace**?
- **What dictionary methods return:** `values()` is values only, `items()` the pairs, and looping over `d` gives the keys. `d.append` doesn't exist.
- **Checking your own input** before changing correct code (an odd `66` output was most likely a missing `C` in the typed input; not confirmed).

**Strengths shown so far:** you spot structure yourself (the empty dictionary before the loop; whether a `for` was really needed), you work out the next step from a hint, and your final programs are correct and tidy.

## Next session
1. Warm-up (5 minutes, no notes): [[13 Codio - Seat allocation]] practice 1, 4, 8, 9, then [[04 Loops]] practice 1, 6, 7 and [[01 Simple data types]] practice 7, 8.
2. Do one **new** Codio problem alone, then check: before you write code, say whether a repeat should **add** or **replace**, and what goes in quotes.
3. Re-submit [[10 Codio - cross_check]], submit [[11 Codio - restricted_included]], and type [[12 Codio - Sort some sums]] and [[13 Codio - Seat allocation]] into Codio.
4. Answer the open tuple check in [[08 Dictionaries, tuples and strings]].
5. Practise 02, 03 and 05 (not yet gone through with the tutor).
