# Functional-programming recordings — source review

## Scope

Four newly found BUCI063H7 videos in `~/Downloads/` were reviewed through their **complete embedded subtitle tracks and selected original video frames**. This was not uninterrupted playback. No external textbook, web source or speech-transcription model supplied the teaching methods.

Embedded `mov_text` subtitles were extracted with ffmpeg, preserving start/end times in the repository's existing `[hh:mm:ss.mmm --> hh:mm:ss.mmm] text` format. Styling tags were removed; spoken wording, including recognition errors, was retained. `provenance.json` records original video paths, SHA-256 digests and every captured frame time. Videos remain in Downloads, not in git.

| Recording | Duration | Caption entries | Revision note |
|---|---|---|---|
| Functional programming and list comprehension expressions | 19:32.615 | 147 | 45 Functional programming and comprehensions |
| Higher order functions | 28:59.185 | 207 | 46 Higher-order functions |
| Iterators | 14:26.699 | 111 | 47 Iterators |
| Map, filter and other built-in higher-order functions | 13:37.399 | 104 | 48 Map filter and built-in functions |

## Frame index

Individual JPEGs use `<group>-<seconds padded to four digits>.jpg`. Four temporary contact sheets were used during inspection; the individual evidence frames are retained.

| Group | Captured times | What was checked |
|---|---|---|
| comprehensions | 07:40, 10:10, 10:40, 11:15, 12:40, 13:40, 16:20, 18:40, 19:05 | Tuple and list names, set braces, trailing condition, nested-pair order, corrected NameError, square expression, actual input values, predicate definition and `[2, 4]` output |
| higher-order | 05:00, 07:00, 09:10, 09:20, 12:00, 15:50, 20:50, 23:00, 24:20, 26:20, 28:05 | Fixed and generalised sums, function-first argument order, math.sqrt, frames/function references, fixed vec_double, exact vectorize/new_func nesting, three-value factory test, parent references, Callable annotation |
| iterators | 01:25, 04:40, 07:15, 09:00, 11:20, 12:35, 13:45 | Eager code already has break, lazy while/next, even-number failure case, intermediate for-loop edit, conversion alternatives, iter(x), range annotation discrepancy |
| builtins | 02:50, 05:00, 06:50, 08:10, 08:20, 10:30, 11:08, 12:15, 13:10 | Map type/object/output, filter predicate and input, enumerate source/output, zip pairs and triples, shortened input/output, sorted result type and original-list mutation contrast |

## Caption and spoken discrepancies

- **Comprehensions, 00:15:21 and input demonstration:** caption recognition loses `int` in places. The frame at 00:16:20 shows `nums = [int(x) for x in input().split()]` and input `1 3 5 2 6`. Notes follow the visible code and input.
- **Higher-order functions, 00:04:42–00:05:22:** spoken/captioned “one plus four plus six plus eight” accompanies code doubling `[1, 2, 3, 4]`. The actual first contribution is 2 and the total is 20.
- **Higher-order functions, 00:22:18 onward:** captions vary between vectorised/rectories and similar words. The actual function is `vectorize`, with nested `new_func` and outer `return new_func`. Its displayed test uses `[1, 2, 3]`, not the earlier four-element vector.
- **Higher-order functions, 00:27:21 onward:** `Callable[[int], int]` is displayed while an earlier sqrt call remains on screen. The note uses the compatible double example and explicitly flags the float-returning sqrt limitation.
- **Iterators, 00:03:03–00:03:12:** the narration describes checking every element, but the initial code already has break. Notes identify full materialisation before searching as the unavoidable eager cost.
- **Iterators, 00:09:00:** the intermediate for-loop edit still has `next_value` in the condition. The lecturer corrects it to `y` at 00:09:07–00:09:20. The notes reproduce the corrected code.
- **Iterators, 00:10:34–00:10:51:** parentheses produce an iterator, not a tuple comprehension. The lecturer's broader claim that tuple immutability explains the syntax is not presented as a proven language-design rule.
- **Iterators, 00:13:45:** the displayed range annotation is `Iterator[int]`; `range` is actually iterable rather than itself an iterator. This is labelled as a checked correction, not passed off as the lecturer's claim. The generator's valid annotation is retained.
- **Built-ins, 00:11:12–00:11:26:** the equal-length statement is contradicted by the displayed shortened-input zip result. Notes use the two resulting tuples, i.e. stop at the shortest input.
- **Built-ins, 00:12:04–00:12:20:** sorted returns a materialised list, not an iterator. Calling it “not iterable” would be wrong; the module has already established that lists are iterable.

## Verification

Run from the repository root:

```sh
python lectures/BUCI063H7/functional-review/verify.py
```

This executable source replay retains lecturer function/variable names and checks the lecture examples and computed practice results, plus the labelled source-accuracy corrections. It is not a learner exercise file. The preparation also replays the Markdown Python blocks, checks their displayed outputs, and validates note/worksheet links and answer-callout counts; results are recorded in `verification.md`.

The deliberately memory-exhausting eager example was not run. No static type checker was installed or run, and the original Codio visualiser was not executed: its captured diagrams were inspected. No learner mastery is inferred.

## Delegation record

One optional read-only `scout` evidence-audit launch was attempted. The configured `openai-codex/gpt-5.3-codex-spark` model was absent from the active registry, so **no child ran**. This was reported immediately; no alternate CLI or remote-machine operation was used. Source review and acceptance were performed directly by the lead. The failed task is logged in the adjacent repository-local provenance record; no outside-repository ledger was modified.
