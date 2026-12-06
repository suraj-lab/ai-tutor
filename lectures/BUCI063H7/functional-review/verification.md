# Preparation verification

**Result: PASS.** This verifies prepared teaching material, not learner understanding.

## Runnable reference replay

Command:

```sh
python lectures/BUCI063H7/functional-review/verify.py
```

Observed result:

```text
PASS: lecture examples, practice computations, exhaustion and source-accuracy checks
```

The file contains the lecturer's `double`, `square`, fixed/generalised sum functions, fixed vector transformation, `vectorize`/`new_func`, and `plus`, with assert-based checks for their source examples and the computed practice answers. It checks expected `StopIteration`, misuse of `plus()` as a map argument, the range/iterator distinction and the shortened zip example.

## Markdown replay and structural checks

The preparation check executed every Python code fence in notes 45–48 and worksheets 45–48, including code nested inside reveal-answer callouts. Blocks were run in note order with their earlier definitions available; worksheets received the explicitly referenced lecture definitions. The input example used `1 3 5 2 6` through a patched `input()`.

Observed final result:

```text
PASS: source replay and all Markdown code examples
Python blocks: 42
displayed outputs: 28
answer callouts: 40
links: 50
captions: 569
evidence frames: 36
Errors: 0
PASS: source hashes, timestamp ordering, links and blank worksheets
```

Checks included:

- Exact stdout comparison for 28 displayed-output blocks.
- Fresh-call assertions for the short practice function definitions and factory result.
- Ten answer callouts in each of four revision notes, and required note sections/frontmatter.
- All four learner worksheets retain unknown `?` cells and have no answer-reveal callouts.
- All 50 scanned note/source links in the nine new learning documents resolve. Code such as `Callable[[int], int]` is excluded from wikilink scanning.
- All 569 caption entries have valid, ordered start/end timestamps.
- All four source video SHA-256 values match `provenance.json`.
- The 36 retained frame timestamps agree with the source record. Temporary contact-sheet duplicates were removed; individual evidence frames remain.
- The existing Obsidian `Learning` symlink resolves to this repository's `notes/Learning`, so no additional vault copy or system configuration change was needed.

## Scope and limitations

Reviewed full embedded subtitles and selected video frames, not uninterrupted playback. Caption wording is retained despite recognition errors; visible code resolves the important ambiguities listed in README.md. No outside teaching source or alternative solution method was used.

Did not run intentionally memory-exhausting examples, install a type checker, or execute the original Codio visualiser. No learner `main.py`, existing worksheet, `.obsidian` file or existing practice folder was edited. Only the course map and programming progress index were updated among existing tracked files. No commit or push was made.

The optional cloud source-audit agent could not launch because its configured model was unavailable. No independent review result is claimed; the failed attempt is recorded in repository-local provenance.
