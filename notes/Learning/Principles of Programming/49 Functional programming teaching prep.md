---
topic: "Teaching plan: functional programming"
lecture: "Functional programming and list comprehension expressions; Higher order functions; Iterators; Map, filter and other built-in higher-order functions"
---
# Functional programming — four prepared lessons

**The question:** How do we progress from explicit loops to collection transformations, functions as values and on-demand iteration?
**The answer:** First read a comprehension, then separate a function from its result, then trace one requested value at a time, and finally choose the matching built-in.

> [!tip] The one idea
> Keep three questions separate: **what supplies the input, what operation happens, and when is its result created?**

**Status: prepared, not taught.** These are future lesson plans, not records of learner performance. The sequence follows the recordings' dependencies: Higher order functions explicitly revisits the comprehension lecture; Iterators refers back to higher-order-function hints; the built-in-functions lecture refers back to iterator materialisation. Note numbers are not claimed as official course-topic numbers.

| Lesson | Revision note | Linked worksheet to use when teaching | Status |
|---|---|---|---|
| 1 | [[45 Functional programming and comprehensions]] | [[Worksheet 45 comprehensions]] | Prepared, not taught |
| 2 | [[46 Higher-order functions]] | [[Worksheet 46 higher-order functions]] | Prepared, not taught |
| 3 | [[47 Iterators]] | [[Worksheet 47 iterators]] | Prepared, not taught |
| 4 | [[48 Map filter and built-in functions]] | [[Worksheet 48 built-in functions]] | Prepared, not taught |

## Delivery rules

- Ask which topic the learner wants; do not displace the existing functions/Battleships priorities in [[00 Progress]].
- Before teaching, read `config/learning-philosophy.md`, the selected transcript, this plan and the relevant progress entry. Link the selected worksheet with `link_md` **before working**. The four blank worksheets already exist.
- Establish the concept first, then pin the example, then take the first step. Name the recording and timestamp before every method.
- One question per message. Restate the current code, values and relevant trace rows in chat. The learner reads chat; do not require scrolling through the notes.
- Predict, explain, then run. Answer callouts belong in the revision notes, not in the blank worksheet before the attempt.
- Use only the single demonstrated method required by the question. If the recording skips a needed step, say so and ask before improvising.
- Worksheets are paper/trace practice. If executable practice is requested later, use the existing VS Code `practice/` runner and never write the learner's `main.py`.

## Lesson 1 — Read a transformation rather than memorising syntax

**Sources and order:** Functional programming and list comprehension expressions, 00:00:00–00:04:57 (paradigms and motivation), 00:06:04–00:09:38 (loop, comprehension, materialisation), 00:09:38–00:11:23 (set and condition), 00:11:23–00:14:55 (nested clauses and expressions), 00:14:55–00:19:32 (input conversion and predicate).

**Probe:** with `collection_a = (1, 2, 3)`, ask for the values supplied by the existing `for` loop. If that is unclear, practise that loop before showing compressed syntax.

**Teaching arc:**
1. Explain the functional restriction: outputs depend on input parameters, not changing globals. The recording discusses benefits, not a new parallel-execution API.
2. Pin `[x for x in collection_a]`; identify the input-supplying clause and the output expression separately. Trace the worksheet's first column before extending it.
3. Explain that a new list has been materialised. Contrast braces for the demonstrated set result; retain existing knowledge about distinct values and unordered sets.
4. Add `if x >= 2`, then independently change the output expression to `x ** 2`. Only combine them after the learner can explain each role.
5. For two `for` clauses, hand-trace all three `y` values while `x` stays fixed. Do not silently substitute zip.
6. Break `[int(x) for x in input().split()]` into its three stages using the lecture's visible input `1 3 5 2 6`.
7. Introduce the demonstrated Boolean predicate `is_even`, then predict which original values survive.

**Move on when:** a fresh three-value trace correctly separates supply, selection and transformation, and the learner explains why `.split()` alone leaves strings. A memorised expression is not sufficient evidence.

**Do not add:** recursion (only announced for later), deeply nested tricks, or retroactive comprehension rewrites of earlier restricted exercises.

## Lesson 2 — Pass an operation; then return an operation

**Sources and order:** Higher order functions, 00:00:01–00:03:57 (definition), 00:03:57–00:07:49 (duplication), 00:07:49–00:12:22 (function parameter), 00:12:22–00:18:03 (memory trace), 00:18:03–00:24:34 (returning a function), 00:24:34–00:27:21 (parent references), 00:27:21–00:28:59 (Callable).

**Probe:** distinguish `double`, `double(3)`, and the value returned by `sum_function_vector`. This specifically revisits the existing difficulty with caller/parameter/return; do not assume earlier passing project checks settled it.

**Teaching arc, first half:**
1. Establish that functions can be values. Use the duplicated doubling/squaring loops to motivate the function parameter, not a new abstraction from elsewhere.
2. Pin `sum_function_vector(double, [1, 2, 3, 4])`. Draw the arrow from `f` to the double function object.
3. Trace one `f(x)` return and one updated total at a time. Then trace the square call with the same loop.
4. Only after the role of `f` is clear, read the imported `math.sqrt` call in the recording. Keep the sum result distinct from a list of transformed values.

**Teaching arc, second half:**
5. Establish the different task: make a **new vector**, not a scalar total and not an in-place mutation. Inspect the recording's fixed `vec_double` first.
6. Read `vectorize` with its exact nesting and two different returns. First predict what `vectorize(double)` returns; only afterwards call the returned function on `[1, 2, 3]`.
7. Draw separate returned functions with parent references `f1 → double` and `f2 → square`, as in the visualiser.
8. Read `Callable[[int], int]` only after the actual calls make sense. Use the compatible integer example, not the slide's retained sqrt call as evidence of correct static typing.

**Move on when:** the learner can explain a fresh function-parameter trace without hints and distinguish the factory's function result from the returned function's list result. Split this lesson across sessions if needed; stop at the concept boundary rather than rushing the nested function.

**Do not add:** decorators, a different factory implementation, advanced typing, or additional closure machinery not developed in the recording.

## Lesson 3 — When is a square created?

**Sources and order:** Iterators, 00:00:36–00:03:27 (materialised search), 00:03:27–00:06:55 (iterator and explicit next), 00:06:55–00:08:16 (exhaustion), 00:08:16–00:09:49 (for rewrite), 00:09:49–00:12:59 (notation and conversions), 00:12:59–00:14:26 (hints).

**Probe:** for `[square(x) for x in list_x]`, ask whether all squares already exist before the following search begins.

**Teaching arc:**
1. Pin the lecture's list-based search and identify the extra materialised list. The code already has `break`; the cost is not necessarily a full subsequent search.
2. Change only the brackets to the demonstrated iterator form. Trace each explicit request up to the square of 3; distinguish stopping requests from precomputing all squares.
3. Remove the match using even inputs. Predict exhaustion, then identify `StopIteration` from the lecture's demonstration.
4. Use the lecturer's `for y in it_squares_x` rewrite and corrected `if y == 9`. Hand-trace the worksheet's smaller source range. No-match stdout is empty, not `False`.
5. Read the conversion slide as alternatives using fresh iterators. Explain that materialising the result deliberately uses memory again.
6. Finish with the valid generator `Iterator[int]` annotation, keeping the recording's range annotation slip clearly separated.

**Move on when:** the learner can explain when values are requested, why explicit `next` can raise, and why the shown `for` loop ends cleanly with no output in the no-match case.

**Do not add:** deliberately huge allocations, custom iterator protocols, `yield`, or a replacement `any`/membership search. Consumption details are clearly labelled in the revision note, not prerequisites for this lesson's questions.

## Lesson 4 — Choose the job, then trace the values

**Sources and order:** Map, filter and other built-in higher-order functions, 00:00:01–00:05:08 (map and materialisation), 00:05:08–00:07:20 (filter), 00:07:20–00:08:39 (enumerate), 00:08:39–00:11:26 (zip), 00:11:26–00:13:37 (sorted versus sort).

**Probe:** ask which earlier idea a function taking another function uses. Then inspect just one `plus(a_value, b_value)` result before predicting a full list.

**Teaching arc:**
1. Map: one result per matching position; the operation's argument count determines how many iterables this example supplies.
2. Explain the map object representation, then `list(it)` as materialisation. Do not memorise object addresses.
3. Filter: the Boolean decides whether to keep the original value. Contrast its output with map's transformation, without introducing another implementation route.
4. Enumerate: trace one `(position, value)` tuple, then the remaining rows.
5. Zip: trace corresponding positions, then the recording's shortened input. Use the visible two-tuple output to resolve the spoken equal-length slip.
6. Sorted: record both `x` and `result` before the in-place `x.sort()`. Ask which object changed rather than just which list looks sorted.

**Move on when:** fresh predictions correctly distinguish transform/select/number/pair/sort, and the learner can explain the shortest-input zip result and original-versus-new list after sorting.

**Do not add:** optional enumerate starts, zip modes, sorting keys, lambda or additional library functions. The recording does not work those methods here.

## Source review and acceptance

- Full embedded subtitle tracks read; selected original video frames inspected. This was **not uninterrupted playback** of all four videos.
- [Evidence and limitations](../../../lectures/BUCI063H7/functional-review/README.md) records exact frame times and source hashes.
- Runnable verification: `python lectures/BUCI063H7/functional-review/verify.py`. Covers source examples, numerical/list practice answers, expected exhaustion and the range/zip discrepancies. Markdown examples were also replayed during preparation; see the verification record.
- All answer callouts are in notes; learner worksheets retain `?` cells. No learner Python files were written.
- No learning result is inferred from creating notes or running preparation checks. Update [[00 Progress]] only with actual attempts and evidence when a lesson is taught.

## Start when chosen

Link [[Worksheet 45 comprehensions]] if starting the sequence, or the corresponding worksheet if another topic is chosen. Keep the existing next-session priorities unless the learner chooses otherwise.
