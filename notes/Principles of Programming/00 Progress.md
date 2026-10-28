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
| 24 | [[24 Data types and memory]] | Topic 4.1: stack vs heap | ✅ | ❌ not started |
| 25 | [[25 Aliasing, copy and deep copy]] | Topic 4.2: aliasing, shallow vs deep copy | ✅ | ❌ not started |
| 26 | [[26 Functions and memory]] | Topic 4.3: call by value vs call by reference | ✅ | ❌ not started |

## Codio problems
| # | Problem | Status |
|---|---|---|
| 09 | [[09 Codio - rev]] | ✅ all three implementations accepted. Edge cases `[]` and `[9]` checked in Python. |
| 10 | [[10 Codio - cross_check]] | 🟡 first implementation: fix the indentation. Second implementation: the `and` blank was worked out together. Not yet re-submitted in Codio. |
| 11 | [[11 Codio - restricted_included]] | 🟡 worked out together (`set()` placement, `el not in`). Not yet submitted in Codio. |
| 12 | [[12 Codio - Sort some sums]] | ✅ the lecturer's solution (nested loops, `int(a) + int(b) == 10`) is written up and explained line by line. 🟡 Not yet typed and run by you in Codio. |
| 13 | [[13 Codio - Seat allocation]] | ✅ solved with the tutor: your final program (`d[name] = passenger`, `print("\n".join(d.values()))`) gives the expected output on the example and edge cases. 🟡 Not yet submitted in Codio. |
| 14 | [[14 Codio - Even positions]] | ✅ solved with the tutor (`i % 2 == 0`, `print(x, end=" ")`). 🟡 Not yet submitted in Codio. |
| 15 | [[15 Codio - Neighbours of same sign]] | ✅ solved with the tutor, **Check 1 failed once** on the missing parentheses around the sign test; the fixed version passes. 🟡 Not yet submitted in Codio. |
| 16 | [[16 Codio - Number of distinct elements]] | ✅ solved with the tutor (`count = 1`, `range(1, len(nums))`, `nums[i] != nums[i-1]`). 🟡 Not yet submitted in Codio. |
| 17 | [[17 Codio - Swap min and max]] | ✅ solved with the tutor (track `min_i`/`max_i`, tuple swap). 🟡 Not yet submitted in Codio. |
| 18 | [[18 Codio - Two sequences]] | ✅ solved with the tutor after several rewrites; `not in`, `append`, `sort()` after conversion. 🟡 Not yet submitted in Codio. |
| 19 | [[19 Codio - First and last occurrence]] | ✅ solved with the tutor: `first`/`last` sentinels, one pass, three-branch output. 🟡 Not yet submitted in Codio. |
| 20 | [[20 Codio - Number of distinct numbers]] | ✅ `len(set(nums))`, three lines. 🟡 Not yet submitted in Codio. |
| 21 | [[21 Codio - Number of common numbers]] | ✅ `len(set(seq1) & set(seq2))` — first exercise to use set intersection. 🟡 Not yet submitted in Codio. |
| 22 | [[22 Codio - Dictionary of synonyms]] | ✅ bidirectional dictionary (`d[a] = b` **and** `d[b] = a`), `int(input())` for the count. 🟡 Not yet submitted in Codio. |

**Synthesis lesson for topic 3:** [[23 Topic 3 lesson - Collections in practice]] — the two decisions (which type, which loop) plus the eleven rules that follow from them. Read this before any new topic 3 problem.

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

**From the five Codio problems of 25/10** ([[14 Codio - Even positions|14]]–[[18 Codio - Two sequences|18]]) — the biggest theme by far
- **Which loop shape?** The single most repeated error. **Values** loop (`for x in nums`) when you only *read* an element; **positions** loop (`for i in range(len(nums))`) when you need the position or write back into the slot. Typed `range(...)` for read-only loops more than once.
- **`and` binds tighter than `or`.** Cost a failed Codio check on [[15 Codio - Neighbours of same sign|15]]: `not found and (A) or (B)` guards only `A`. Wrap the whole condition.
- **Strings sort character by character.** `'20' < '4'` is `True`, so `sort()` before `int()` gives the wrong order ([[18 Codio - Two sequences|18]]). Convert **first**, sort **last**.
- **`int()` takes one value, not a list.** `int(seq1)` gives `TypeError`; use a loop over positions.
- **Method vs function:** `seq1.sort()`, never `sort(seq1)`. And `sort()`/`append()` return `None` — don't assign them.
- **Call vs reference:** `num2 = (input)` stores the function itself; it must be `num2 = input()`.
- **`=` vs `append`:** `new_seq = [x]` destroys the list each pass and stores the index. `append` grows it.
- **Don't nest independent loops:** converting `seq2` inside the `seq1` loop did 20 writes for 4 elements.
- **`range(len(...) - 1)`** whenever the body uses `i+1`, or you get `IndexError` on the last pass.
- **`if` is a branch, not a loop** — and it only belongs where there is genuinely a condition to test (not around an unconditional conversion).

**Strengths shown in the 25/10 session:** you caught that `" ".join(str(x) for x in ...)` uses a construct the lectures never taught and refused to use it — that instinct is worth keeping. You also got the min/max tracking and the sorted-neighbour counting largely yourself, and you asked *why* each thing worked rather than just accepting it.

**From the sets/dicts problems ([[19 Codio - First and last occurrence|19]]–[[22 Codio - Dictionary of synonyms|22]])**
- **You questioned whether `&` had been taught.** It had — lecture 3.2, 00:27:52, and it is already in [[07 Lists and sets]] practice Q4. Good instinct to check rather than assume, but re-read the note before doubting a tool: the set operators (`|`, `&`, `-`) are all in 3.2.
- **New pattern worth remembering: `int(input())`.** When the first line is a **count** rather than data, it needs `int()` before `range(...)` can use it ([[22 Codio - Dictionary of synonyms]]).
- **Bidirectional mapping.** "Every word is a synonym of the other" means two assignments per pair. Storing one direction leaves half the lookups raising `KeyError`.
- **Same question, different constraint.** [[16 Codio - Number of distinct elements]] banned sets and gave sorted input (loop needed); [[20 Codio - Number of distinct numbers]] suggests sets and drops the ordering (no loop needed). Read the constraint before choosing the tool.

**Strengths shown so far:** you spot structure yourself (the empty dictionary before the loop; whether a `for` was really needed), you work out the next step from a hint, and your final programs are correct and tidy.

## Queued to learn later
- **Vector map (`u = M v`)** - saved example: `~/Projects/ai-tutor/codio-solutions/27_vector_map.py`. Two versions of the same loop: fruitful `vector_map(M, v, n)` returns a new list `u`; non-fruitful `vector_map_update(M, v, n)` overwrites `v` in place and returns `None`. The idea to drill: the update version needs `copy_vector = v[:]` first, because writing `v[0]` corrupts `v[0]` for every later row (aliasing, [[25 Aliasing, copy and deep copy]]). Pairs with [[26 Functions and memory]]: only the non-fruitful one can change the caller's list.

## Next session
1. **Topic 4 is transcribed and noted (24–26), but not taught yet.** Start with [[24 Data types and memory]], then 25, then 26 — they build strictly in that order.
2. **Loop shape drill.** For each of [[14 Codio - Even positions|14]]–[[18 Codio - Two sequences|18]], cover the code and say aloud: *values or positions, and why?*
3. **Warm-up, no notes:** [[18 Codio - Two sequences]] practice 1, 3, 4, 5, then [[15 Codio - Neighbours of same sign]] practice 3, 4, 5.
4. **The sorting trap, from memory:** write out why `'20' < '4'` and what order the conversion/filter/sort steps must go in.
5. Re-submit [[10 Codio - cross_check]], submit [[11 Codio - restricted_included]], and type [[12 Codio - Sort some sums]] and [[13 Codio - Seat allocation]] into Codio.
6. Submit [[14 Codio - Even positions|14]]–[[22 Codio - Dictionary of synonyms|22]] in Codio (all nine solved here but not yet submitted).
7. Re-read the set operators in [[07 Lists and sets]] (00:27:00–00:28:22) before the next sets problem, so `|` / `&` / `-` are not doubted again.
8. Answer the open tuple check in [[08 Dictionaries, tuples and strings]].
9. Practise 02, 03 and 05 (not yet gone through with the tutor).
