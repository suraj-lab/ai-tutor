# Principles of Programming (BUCI063H7), progress log

**Lectures:** `~/ai-tutor/lectures/BUCI063H7/` (Python; transcripts beside the videos)
**Exercises:** Codio Parsons problems (drag and drop; indentation matters; no `??` left in)
**How the notes work:** each lecture note has the lecture's timestamps, a worked example under each idea, common slips, and practice questions with a click-to-reveal answer.

## Lecture notes
| # | Note | Lecture | Notes written | Practised with the tutor |
|---|---|---|---|---|
| 01 | [[01 Simple data types]] | Topic 1: types, arithmetic, Boolean expressions | ✅ | 🟡 `and` / `or` needed a worked example |
| 02 | [[02 Variables, assignment, input and output]] | Topic 1 | ✅ | 🟡 08/11: first prediction `7,2` (read `b` as changed). After tracing line by line, `b` stays 5 and the output is `7 5`. Comma slip (`print` uses a space). `input()` is text: `31` first, then `'1'` vs `1` clarified, `int(x) + 1` right. Worksheet: [[Worksheet 02 variables]]. |
| 03 | [[03 Conditions]] | Topic 1: `if`, `elif`, `else` | ✅ | 🟡 08/11: [[Worksheet 03 conditions]]. Single `if`: the unindented `print` runs even when the body doesn't (first answer dropped it). `if`/`else` and `if`/`elif`/`else` predicted right for 0 and -2. `==` vs `=` explained back correctly. `=>` was used once (Python: `>=`). Writing an `if`/`elif`/`else` yourself: `practice/03_sign` passed 5/5 in VS Code (08/11). Not yet: nested tests. |
| 04 | [[04 Loops]] | Topic 2: `while`, `for`, `range` | ✅ | 🟡 `range` with a negative step missed once, then right |
| 05 | [[05 Functions]] | Topic 2 | ✅ | 🟡 09/11: first guided project function, `ship_type`, saved and passed three local checks. Caller/parameter/return understanding is not yet established; unaided return-placement practice remains pending. Resume [[Worksheet Battleships 01 ship_type]]. | 04/12: [[Worksheet 05 functions]]. Traced `next_number` row by row. Slips: put the `10` on the heap (ints sit in the box, 24); said `n` shares `a`'s box; said `k` survives the call. Then `return` in a loop (source: the cross_check session, **not a lecture**): `return True` inside the loop given as an answer three times (after pass 1, 'first pass True then second False', and `return False` for a name not in `b2`). Right at the end: traced `{jim: 54321}` vs `{jim: 99999}` to `False`. Still 🟡: the idea 'the first `return` that runs ends the function' was told to me, not found.
| 06 | [[06 Objects, methods and mutation]] | Topic 3.1 | ✅ | ✅ refreshed |
| 07 | [[07 Lists and sets]] | Topic 3.2 | ✅ | ✅ refreshed |
| 08 | [[08 Dictionaries, tuples and strings]] | Topic 3.3 | ✅ | 🟡 tuple check (`t[0] = 5` vs `t[1].append(4)`) not answered by me yet |
| 24 | [[24 Data types and memory]] | Topic 4.1: stack vs heap | ✅ | 🟡 31/10 taught — the reference model landed only through the diagram; the *reason* (fixed-size vs growable) was never stated back |
| 25 | [[25 Aliasing, copy and deep copy]] | Topic 4.2: aliasing, shallow vs deep copy | ✅ | 🟡 31/10 taught — the depth rule holds one step at a time, and inverted twice when two changes were judged together |
| 26 | [[26 Functions and memory]] | Topic 4.3: call by value vs call by reference | ✅ | 🟡 08/11: [[Worksheet 26 functions and memory]]. Int and string calls (by value), list argument (by reference) and returned list all right. Rebinding (`lst = [...]`) wrong first, right once drawn as boxes. No unaided check yet. |
| 28 | [[28 Files]] | New recording; course-topic number unconfirmed | ✅ | ❌ prepared, not taught. [[Worksheet 28 files]]; embedded subtitles and displayed code reviewed. |
| 29 | [[29 Modules and exceptions]] | New recording; course-topic number unconfirmed | ✅ | ❌ prepared, not taught. [[Worksheet 29 modules and exceptions]]; start with a caller/parameter/return trace. |
| 30 | [[30 Type hints basics]] | New recording; course-topic number unconfirmed | ✅ | ❌ prepared, not taught. [[Worksheet 30 type hints]]; static-checker output comes from the lecture, not a local mypy run. |
| 36 | [[36 Objects and classes]] | OOP recording; course-topic number unconfirmed | ✅ | ❌ prepared, not taught. [[Worksheet 36 objects and classes]] |
| 37 | [[37 Constructors and self]] | OOP recording; course-topic number unconfirmed | ✅ | ❌ prepared, not taught. [[Worksheet 37 constructors and self]] |
| 38 | [[38 Encapsulation]] | OOP recording; course-topic number unconfirmed | ✅ | ❌ prepared, not taught. [[Worksheet 38 encapsulation]] |
| 39 | [[39 Object memory]] | OOP recording; course-topic number unconfirmed | ✅ | ❌ prepared, not taught. [[Worksheet 39 object memory]] |
| 40 | [[40 Overloading]] | OOP recording; course-topic number unconfirmed | ✅ | ❌ prepared, not taught. [[Worksheet 40 overloading]] |
| 42 | [[42 Inheritance]] | OOP recording; course-topic number unconfirmed | ✅ | ❌ notes only, not taught. |
| 43 | [[43 Polymorphism]] | OOP recording; course-topic number unconfirmed | ✅ | ❌ notes only, not taught. |
| 44 | [[44 Extra features of classes]] | OOP recording (class constants, `__str__`, `None`); course-topic number unconfirmed | ✅ | ❌ notes only, not taught. |
| 45 | [[45 Functional programming and comprehensions]] | Functional programming and list comprehension expressions | ✅ | ❌ prepared, not taught. [[Worksheet 45 comprehensions]] |
| 46 | [[46 Higher-order functions]] | Higher order functions | ✅ | ❌ prepared, not taught. [[Worksheet 46 higher-order functions]] |
| 47 | [[47 Iterators]] | Iterators | ✅ | ❌ prepared, not taught. [[Worksheet 47 iterators]] |
| 48 | [[48 Map filter and built-in functions]] | Map, filter and other built-in higher-order functions | ✅ | ❌ prepared, not taught. [[Worksheet 48 built-in functions]] |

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

## Diagnostic sweep — 31/10 (unaided, 8 questions)

First unaided recall check of the module: 3 right, 3 wrong, 1 declined, 1 not escalated.

| Strand | Held | Breaks |
|---|---|---|
| 1 Types and expressions | `and`/`or` in conditions, inclusive bounds | `or` returns an **operand** — `x or y` with `x = 0` gives `7`, not `True` |
| 2 Control flow | — untested below the miss | `range(5, 0, -2)` declined, not answered |
| 3 Functions | signature, calling, parameters | **where `return` goes**: an `else` inside the loop fired on the first element |
| 4 Collections | list/set/dict choice | `sort()` / `append()` / `add` return **`None`** |
| 5 Loops | write-back needs positions, `range(len(nums))` | not escalated — the top held |
| 6 Memory | `a[:]` makes an independent list | **mutation propagates, rebinding doesn't** |

**The theme is one question, not four:** *what does this statement or name actually produce?* `or` yields a value, `sort()` yields `None`, `return` leaves the function there, `nums = [9]` rebinds a local name and never reaches the caller. That is topic 4, which is why the misses cluster there.

**What this revises in the tables above.** The Codio ✅ column was earned *with* the tutor, so it measures recognition-in-context, not recall:

- [[05 Functions]] → **❌** — return placement failed unaided.
- [[08 Dictionaries, tuples and strings]] → **❌** — the `None` return failed unaided.
- [[04 Loops]] → stays 🟡 — the negative step was declined, not proved.
- [[25 Aliasing, copy and deep copy]] → **part-held** — slice copy right, the alias case untested.
- [[26 Functions and memory]] → **confirmed ceiling** — mutation vs rebinding.

**The order this sets:** [[24 Data types and memory]] → [[25 Aliasing, copy and deep copy]] → [[26 Functions and memory]], because the ceiling sits at 4.3 and 4.1–4.2 are what it stands on. Then drill the two invariants (return after the loop; methods that return `None`) and the negative step as *practice*, never as re-teaching.

## Weak spots so far

**From 15/11 (Battleships `ship_from_input`)** — writing code that has to run
- `=` vs `==` inside a condition; a `while` used as an `if` (nothing changes, so it would loop forever).
- Empty `if`/`elif` bodies are a `SyntaxError`, so a plan cannot be stubbed with blanks in a file.
- `append` vs `add`: sets have `add`. `{}` is an empty dict, `set()` is the empty set.
- Saving: three rounds lost to unsaved edits and to typing in `prototype_battleships.py` instead of `battleships.py`.

**From 15/11 (Battleships `ok_to_place_ship_at`)** — one item, or the whole bunch
- `return True` indented **inside** the `for`, so the function answered after the first square. Three earlier cases passed by luck, because their first square happened to be legal; only a case whose second square was illegal exposed it. Same question as `best = 0` on 31/10.
- Building a collection and never filling it: `occupied = set()` with the fill loop missing, so every check silently passed.
- "Union loop" and `|` are not language from the lessons. Plain nested `for` plus `.add` is the version to use.

**From the 31/10 lesson (4.1–4.2)** — one rule, four appearances

- **Where a variable is created.** Anything holding **one row's worth** goes inside the loop over rows; anything holding **all rows** stays outside. `out` / `N` outside; `total`, `count`, `best`, `row` inside. Three failures on the same matrix, `[[5, 1], [2, 3]]`:

| `best = 0` placed | output | symptom |
|---|---|---|
| outside the outer loop | `[5, 5]` | carries the previous row's value |
| inside the inner loop | `[1, 3]` | resets per entry, so it keeps the last one |
| inside the outer loop | `[5, 3]` | correct |

- **Copy depth.** `M[:]` and `copy.copy(M)` copy the outer container only — the rows stay shared. A write with two indices (`M[0][0] = 99`) is seen through both names; one index (`M[1] = [7, 8]`) is not. Only `copy.deepcopy` recurses. Copy only where something writes, and no deeper than the write reaches.
- **A copy reads its source.** I ruled out `deepcopy` on a "which one changes the caller's list" question because it touches the list. Reading is not changing: nothing that copies can damage the original.
- **Options are not evidence.** The placement rule was missed from multiple choice three times, then produced correctly in prose. If a question can be answered by elimination, a right answer says nothing.

- **Rebinding vs mutation (08/11).** `lst = [...]` inside a function moves the local name `lst` to a new list and leaves the caller's list alone. `lst[i] = ...` or `append` changes the shared list. Missed first ("new"), right once drawn as boxes. Ask: which box changes?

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
- **Battleships Codio project** — nine helper functions plus `main()`. Active roadmap: [[Battleships lessons]]; corrected overview: [[27 Codio - Battleships]]. Files in `/home/suraj/Documents/Project 1/`. Only `ship_type` has local implementation checks; no independent-understanding claim.
- **Vector map (`u = M v`)** — saved example: `~/ai-tutor/codio-solutions/27_vector_map.py`. Two versions of the same loop: fruitful `vector_map(M, v, n)` returns a new list `u`; non-fruitful `vector_map_update(M, v, n)` overwrites `v` in place and returns `None`. The idea to drill: the update version needs `copy_vector = v[:]` first, because writing `v[0]` corrupts `v[0]` for every later row (aliasing, [[25 Aliasing, copy and deep copy]]). Pairs with [[26 Functions and memory]]: only the non-fruitful one can change the caller's list.

## Next session
- **Hive (project 2) — current priority (14/12).** Hub: [[project-2]] (has the day-by-day schedule). Files: Linux `~/Projects/project-ii`, Windows `C:\Users\suraj\Documents\project-ii` (**no commits, no remote yet**). **Due Sun 3 Jan; plan is to finish by Mon 21 Dec with "cut depth"** (AGENTS.md standing order 8 + project-2 Schedule: one case → skeleton straight away → tests table with calls picked). Done: rules, directions, constructors, `piece_at`, [[Worksheet 04 get_piece]], [[Worksheet 05 piece2repr]], [[Worksheet 06 rel2coords]], [[Worksheet 07 coords2rel]], [[Worksheet 08 is_surrounded]], [[Worksheet 09 can_step]] — each with 5 tests; pytest **7 passed** (15/12). On schedule. **Resume (Wed 16) at `move_to`, then `conf2str`, `save_board`** — no worksheets yet; tutor builds them in cut-depth format at the start. Optional warm-up: say in one line what each of `can_step`'s four checks does, without notes. **18/12 update:** `move_to`, `conf2str`, `save_board` done (Wed items). `read_board` started (Worksheet 13, pass 1). `is_one_hive` not started. Behind the plan by the Thursday items; decision on Mon 21 vs Wed 23 Dec open. **19/12:** `read_board` rules 1–5 typed and checked; paused before `test_read_board` (§4 `?1` open). Rules 6–8 and `is_one_hive` not done. See [[project-2]] Current state. **20/12 evening (desktop):** `test_is_one_hive` typed (11 passed); rule 7 added to `read_board` + test row 9 (mutation-checked). [[Worksheet 15 can_follow_steps]] built; 3 blanks answered (`1`, `self`, `rest`), function **not typed yet**. **Resume: type `can_follow_steps` in `hive.py`, then Worksheet 15 §4 expected values (calls picked), then `Spider.can_follow_steps`.** Status: laptop `hive.py`/`test_hive.py` copied to the desktop 20/12 (hashes match; `.bak-2026-12-19` kept).
- **04/12 (05 Functions):** [[Worksheet 05 functions]] Parts A and B done with tutor help. Next: redo Part B cold on a fresh loop-return function (no notes), then 05 practice items 4-6 (brackets on `pi()`, scope of `k`, `next_number_even`) in [[05 Functions]]. The return-in-a-loop idea is not in the 05 lecture; it comes from [[10 Codio - cross_check]].
- **Battleships `main()` written, 5/5 local scenarios pass (19/11).** [[Worksheet Battleships 10 main]]. Worked out the one-shot trace (`is_water`, `what_hit`, `what_sunk` BEFORE `update_fleet`, because their `not in ship[2]` test fails once the hit is recorded) and the two loops, then fixed the prototype's defects one by one. Slips: `Print` capital P; copying a `...` abbreviation literally; indentation (type prompt inside the retry loop instead of the end of the ship loop); thought `what_sunk` works after recording (it does the recording on a copy itself); read `ship[2]` as "not yet hit" (it is the set of hits). **Still to do:** paste `main()` into Codio and run Codio's own check (the local runner is only my transcription of the scenarios), tidy the leftover `# 1:`/`# 2:` comments, answer worksheet questions 7 and 8 (a longer run with repeated shots, several rejected placements, both ship types).
- **Stopped 09/11; resume 10/11:** stay on `ship_type`. Trace one supplied tuple into parameter `ship` and its returned string back to the caller, using boxes and one step at a time. Then ask for an explanation or prediction on a fresh case before moving on. New lecture notes 28–30 are prepared, not taught; no additional project function was attempted. Session notes were committed and pushed; `/home/suraj/Documents/Project 1/` is outside this repository.
- **Current priority: Battleships (18/11).** [[Battleships lessons]] links the corrected overview and ten function worksheets. Written and passing: `ship_type`, `ship_from_input` (5/5), `ok_to_place_ship_at` (10/10), [[Worksheet Battleships 04 is_sunk|`is_sunk`]] (15/15), [[Worksheet Battleships 05 is_water|`is_water`]] (14/14), [[Worksheet Battleships 06 what_hit|`what_hit`]] (12/12), [[Worksheet Battleships 07 what_sunk|`what_sunk`]] (12/12), [[Worksheet Battleships 08 are_unsunk_left|`are_unsunk_left`]] (9/9), [[Worksheet Battleships 09 update_fleet|`update_fleet`]] (8/8). **Only `main()` is left** — ~35–45 lines, mostly the exact prompt strings from Guide page 2 plus a placement `while` loop and a firing `while` loop; the one ordering rule is `what_sunk` before `update_fleet`. Stopped 18/11 mid-trace: [[Worksheet Battleships 10 main]] question 4 (does it count as water / which ship / will it sink / record / any unsunk — and whether each step needs the fleet *before* or *after* the shot). Resume at that table.
0. **Programming practice now happens in VS Code (from 08/11).** Open the `ai-tutor` folder in VS Code and run `pi` in its terminal. Exercises are in `practice/<exercise>/`: `task.md` holds the question, you write `main.py`, and **Ctrl+Shift+B** runs the Codio-style checks. The tutor reads the results from `practice/.last-check.json`. AI autocomplete is off in this folder. `practice/03_sign` passed 5/5 on 08/11, so that item is closed. The next practice exercise has not been created yet.
1. **24, 25 and 26 are taught (31/10 and 08/11).** [[26 Functions and memory]] is 🟡: re-check the rebinding case unaided. Then 05 Functions (❌), the return-placement drill. After that, practise 24–25 with the idea never named: the 31/10 lesson broke twice on *combinations*, and separate checks don't cover that.
2. **Loop shape drill.** For each of [[14 Codio - Even positions|14]]–[[18 Codio - Two sequences|18]], cover the code and say aloud: *values or positions, and why?*
3. **Warm-up, no notes:** [[18 Codio - Two sequences]] practice 1, 3, 4, 5, then [[15 Codio - Neighbours of same sign]] practice 3, 4, 5.
4. **The sorting trap, from memory:** write out why `'20' < '4'` and what order the conversion/filter/sort steps must go in.
5. Re-submit [[10 Codio - cross_check]], submit [[11 Codio - restricted_included]], and type [[12 Codio - Sort some sums]] and [[13 Codio - Seat allocation]] into Codio.
6. Submit [[14 Codio - Even positions|14]]–[[22 Codio - Dictionary of synonyms|22]] in Codio (all nine solved here but not yet submitted).
7. Re-read the set operators in [[07 Lists and sets]] (00:27:00–00:28:22) before the next sets problem, so `|` / `&` / `-` are not doubted again.
8. Answer the open tuple check in [[08 Dictionaries, tuples and strings]].
9. **Basics (08/11):** 02 started in [[Worksheet 02 variables]]: reassignment and `input` are done. 02 is done (`+=` right). 03 is done (`if`/`elif`/`else` written and checked in `practice/03_sign`). Next is 05 Functions. The rest of the list still stands.
- **19/11 addendum:** Check 1's expected stdout is saved in [[Worksheet Battleships 10 main]] under "Check 1 — expected output"; use it as the first scenario for the stdin→stdout harness. Check 1 failed 18/11 only because `main()` is still the stub.

## Session ratings
Big-project sessions only. Each row says what was done alone, what needed help, and the evidence. Earlier sessions (9 to 18 Nov) weren't rated at the time; the rows above come from commits and notes, not from memory.
| Date | Built | Independent | Hints / scaffolding | Slips | Evidence |
|---|---|---|---|---|---|
| 20/12 evening | Hive: `test_is_one_hive` typed (11 passed), rule 7 in `read_board` + test row 9 typed and verified; `Queen.can_follow_steps` worksheet 15 built, 3 blanks answered, function not yet typed | All 5 expected values of the §4 table (`True, True, True, False, True`); the `?1 = 1`, `?2 = self`, `?3 = rest` blanks of `can_follow_steps`; typing rule 7, test row 9 and `test_is_one_hive`; asked for the line-by-line explanation before typing rather than copying | Cut depth: full `test_is_one_hive` block given to type; rule 7's two lines and row 9 given; `can_follow_steps` skeleton with 3 blanks given; test calls for §4 picked, expected not filled | None in the answers or typing this session. Earlier slips not repeated: row 2 `[]` answered `True` (the guard value), row 4 `False` with the reason `len(reached) != len(B)` | Tutor re-ran `python -m pytest`: 11 passed. With rule 7 removed, `test_read_board` fails at line 192, so row 9 tests rule 7 (mutation check). `can_follow_steps` draft on a scratch copy gives `True, False, False, False, False` for §4. Not observed: whether `can_follow_steps` types correctly (stopped before typing), time spent |
| 20/12 | Hive: `test_read_board` (8 rows) and rule 6 in `read_board` (10 passed); `is_one_hive` written and checked (tests not yet) | `?1` = 5; `?3` = Spider; white queen surrounded in the rule 6 case; black queen not surrounded; `return B` after the `None` error; the row 7 write string (checked correct); `?3`/`?4` and `?5` of `is_one_hive`; `B[0]`; spotting for himself that `read_board` still lacks rules 7–8; fixing his own bad test data in Codio | I gave the full `test_read_board` block to type; the row 6 string needed a worked example and the row 8 string a split table; `?6` needed a hint after "2 pieces"; the `is_one_hive` skeleton (6 blanks) was mine; the guard fix was found by my extra boards, then he fixed it after one hint | `?2` said `False` for capital `Q` (White); `is_surrounded` without the queen and `B`; dropped `return B`; gave file lines instead of a `write` string; "2 pieces" for a `bool` return; file not saved before running; `len(B) == []` guard | After the hint he named `0 == []` as false and applied the `B == []`/`len(B) == 0` fix; pytest 10 passed, rule 6 off makes row 6 fail. Codio work was not observable; only his report |
| 18/12 | Hive: `Piece.move_to` (8 passed), `conf2str` (9 passed, `test_conf2str` 5 asserts), `save_board` (file matches; exempt from tests). Worksheet 13 `read_board` started (skeleton not typed) | `move_to`: deepcopy after one question; the `piece_at` lookup line after a picture and one hint; `test_move_to` rows 1–5 typed after the chained-comparison fix; `conf2str`: min/max and indent lines right first time; the `[0]` idea was yours (after I asked for the first branch); row 2 expected value was a guess (`s`), row 4 and 5 answered on the first question; `save_board`: f-string written after a bug report. | `move_to`: `copy.copy` chosen twice (the first is the trap), `x, y` as the lookup, `is not None == True` chain, `False`/`None` for row 3. `conf2str`: `s` for two spiders, `S then`, the empty `else:` (SyntaxError). `save_board`: `piece2repr(p,B)` with no `[0]`, `{p.x}{p.y}` with no space, `Writes Spider(0,1)` and `p.name` as the letter. | Hints: `move_to`: the two-board picture, one hint for `self.x`; `conf2str`: I ran and showed the output after "I am not sure" (diagram in Worksheet 11 §3b); `save_board`: the bug list. Full skeletons given for all three. Evidence: `python -m pytest` 9 passed (tutor-run, 18/12). `save_board` file for `B1` matches `'S -1 -1\nq 1 1\nS 0 0\ns 0 1\nQ -1 0\n'`. Not observed: the time each item took (I can't time sessions). |
| 19/12 | Hive: `read_board` rules 1–5 typed and checked (`test_read_board` not started) | §2 list `['S', '0', '1']` after one hint; `?1` = 3; the four letters after the quotes/brackets fix; `q -1 1` side `False` after pointing at `piece2repr`; `?2` = Queen; the `side` expression (right logic, gave `isupper()`); `?4` = `kind(n, m, side)`; `?5` = `len(...) != 1 or len(...) != 1`; both blocks typed in `hive.py`; the double `readline` and `return`-vs-`raise` were fixed before I checked (reviewer comment; fixed file already saved at 12:44) | §2 needed the "cut at the spaces, not letters" hint; `?2` needed quotes + brackets; **`?1` (duplicate cell) needed the `piece_at` table, then "still not sure" → "just tell me" and the full answer**; `?3`: `isupper()` replaced by `words[0] == 'Q' or words[0] == 'S'` (not from the recordings); line-by-line explanation requested twice (§3 and again after the fix) | `Q,q,S,s` as a list (no quotes, no brackets); `q` → `True` (uppercase = White); condition copied from `coords2rel` (`piece_at(x, y, B) == None or (...).side != ex.side`) for the duplicate check; `isupper()` (not in the recordings); first `hive.py` save was still the stub when I checked | Tutor re-ran `python -m pytest`: 9 passed (19/12). Direct checks: brief example → 5 pieces and the brief's `conf2str`; duplicate cell, missing black queen, two white queens, two black queens, `X 0 0`, `S a 0`, `S 0` → `IOError`; `save_board` → `read_board` round trip gives the same 5 pieces. Not observed: time spent, and whether the `readline`/`raise` fix was their own catch or the reviewer's |
| 15/12 | Hive: `Queen.is_surrounded` + `test_is_surrounded` (5 asserts); `Piece.can_step` + `test_can_step` (5 asserts) | `is_surrounded` §2 case (`(1,0)` empty); `is_surrounded` typed in `hive.py` correctly first time (blanks not said aloud, went straight to code); test expected values rows 1, 3, 4, 5 (row 2 right but asked "should it be False?"); `can_step` §2 (check b fails); blanks `?1 self`, `?2 self`, `?4 False`, `?5 True`, `?6 False`; test rows 4 (b) and 5 (d) with reasons; row 1 gate-post reasoning (`(2,0)` empty); typed `test_can_step` rows 2–5 from the table | Both skeletons given (cut depth); **filled-in `can_step` given as a full block to type** once blanks were answered; **all 5 asserts of `test_is_surrounded` given** (only `B3` blanks and r2–r6 left); `test_can_step` skeleton with row 1 assert given; explanations on your request before typing — `is_surrounded` once, `can_step` three times (block-by-block, big-picture flow, line by line); your reason: understand what you type rather than copy it, after being distracted (a good habit, not a weakness); hint for `?3` ("`touching` starts False"); row 1 needed the a–d checklist; row 3 needed pointing at check a | Two transcription typos when hand-typing `can_step` (not logic errors; found by tutor review because no `can_step` test existed yet): line 24 `from_x/from_y` for `to_x/to_y`, line 31 `dirs[i+1][0]` for `dirs[i-1][0]` (would crash at `i = 5`); `B3 = r1..r5` (kept the removed spider); asked whether `?` meant empty space; didn't see that r1–r6 had to be defined; gave `0,1` for the `r2` line; `?3 False`; row 3 guessed True with `bs1` on the target | tutor-run `python -m pytest`: 6 passed after `is_surrounded`, 7 passed after `can_step`; code and tests read in `hive.py`/`test_hive.py`. Not observed: whether `can_step` is understood unaided — after the third explanation you said "go" without a check question; rows 4–5 answered right suggest checks b and d are understood |
| 14/12 | Hive: `coords2rel` (6 blocks); `test_coords2rel` rows 1–2 only | Q2 rows 1, 2, 4, 5 of the reversed table (symbol and side right; names written as `@i`/`-i` not real names); `p != None`; `-s1`, `Q1/` for test row 2; the "strings are adjacent positions" insight; `-q1` → (0,1) check | `p != ex` after a 3-case table; row 1 return after a number check (first wrote row 6's `'\\' +`); rows 2–6 of the code copied the pattern alone; `'\\'` fix after I showed the SyntaxError; test explanation (trace diagram) and the neighbour table with piece names given; **rows 1–2 of the test given as full code for you to type** after three requests | Row 3 `/@i` (opposite direction) and row 6 `@i-` before number checks; single `'\'` in two blocks (SyntaxError); "not sure"/"still confused" on what the strings mean until the arrow picture; asked three times for the tests to be written | `coords2rel` → `rel2coords` round-trip gives the original cell for 5 cells × 2 `ex` (tutor-run); pytest 4 passed before `test_coords2rel` was added. Rows 1–2 typed by you; tutor-run pytest: 1 failed (`wq2` for `ws2` in row 2, NameError), 4 passed. Fix done: rows 1–2 typed, pytest 5 passed (tutor-run). Rows 3–5 answers given by tutor after two asks, typed and run: pytest 5 passed (tutor-run). |
| 13/12 | Hive: `get_piece`, `piece2repr`, `rel2coords`, each + 5 tests (4 passed) | All five B1 names after the case/side hints; predicting `None` for `S3`; `s[1]`→`s[1:]` and `n` as the index; `n < 0` for `S0`; `n <= len` from the comparison table; four letter branches in `piece2repr` (after branch 1 was given); `s[:-1]` after one prompt; all six direction branches; test rows 2–5 mostly own choices | `get_piece`: plan, `or` for side/kind after a trace each, `type(...)`/`lambda` given by tutor (both not from lecture); `piece2repr`: skeleton for the letter block, "what is P?"; `rel2coords`: skeletons with blanks for steps 2–5 (cut-depth plan); test row 1 given each time | Names written without letter/number at first; returned positions not objects; `s[0] == 'W'`; `p.x == s[1]` in the filter; thought `ordered[-1]` crashes; `Q1` read as Black twice; letter block inside the loop, missing `:`; `int(s[1:])` copied into `piece2repr`; `(p.x, p.y)` key order; test typos (`B` vs `B1`, `(-1,-1)`, 4 asserts, `[]` as a name); six branches at column 0 | `python -m pytest` → 4 passed (tutor-run); `get_piece(piece2repr(p))` is `p` for all of B1 |
| 11/12 | Hive: game rules, directions, 3 constructors, `piece_at` + `test_piece_at` (1 passed, 5 asserts) | Checks 1, 3, 4, 6–10 on the rules; directions W/SW/SE and the two non-neighbours; `super().__init__` names; `piece_at` loop and returns; test cases 3–5; fixing the test typo | Hints: neighbours off the printed edge; `a` still touching `b`; arguments flow by position (diagram); `self.x = in_x` after two tries; condition after three slips were pointed out; test table rows 1–2 given as examples; walked through lecture 37 constructor pattern on request | `return None` inside the loop (found by tracing); `in_x`/hard-coded numbers in `piece_at`; `W1` for `B1`; `(0,-1)` for `(0,1)` in a test | tutor-run checks on B1; `python -m pytest` → 1 passed |
| 19/11 | Battleships `main()` (5/5 local) | The plan for both phases in your own words; Player 2 loop, `hit` message line, retry `while` condition; spotting that the prototype should be the base | I gave the nesting skeleton for Player 1, the corrected ship block, and the finished Player 2 block to compare against | "After recording" said 3 times for `is_water`/`what_hit`/`what_sunk` before tracing the `and` fixed it; read `ship[2]` as "not yet hit"; `Print`; copied `...` literally; type prompt in the wrong loop; no outer loop | runner output 5/5; the corrections in this session's chat. Not run in Codio yet. |

## New OOP recordings — preparation only

Five new lecture notes (36–40), five blank worksheets, and [[41 Objects and classes teaching prep]] are ready. All remain **not taught**. When choosing OOP, start at [[Worksheet 36 objects and classes]]; this does not replace the existing Battleships and functions priorities above. No claim about learner understanding was made. The course map was left unchanged to preserve its pre-existing edits.

## Functional programming recordings — preparation only

Four lecture notes (45–48), four blank worksheets and [[49 Functional programming teaching prep]] are ready. Each revision note has timestamped source methods, worked examples and ten reveal-answer practice questions. Complete embedded subtitles and selected video frames were reviewed; source discrepancies are explicitly marked. All remain **not taught**. If choosing this sequence next session, begin at [[Worksheet 45 comprehensions]] and link it before teaching. Existing functions/Battleships priorities above are unchanged; no learner-performance or mastery claim was added.
