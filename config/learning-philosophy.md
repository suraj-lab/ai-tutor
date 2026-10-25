# Learning Philosophy

How you learn best. The `teach` skill reads this file and shapes both the
teaching arc and each explanation around it. Edit freely — it's yours.

<!-- Replace the examples below with your own. -->

## Style

- **Use only the lessons so far — no extra material.** Every solution uses only what the module has taught by that point: the lecturers' own methods and `range`/`for`/`if`/`int`/`split`/`append`/`sort` as they appear in the transcripts. **No constructs from outside the module** (generator expressions, `join`, `find`/`rfind`, list comprehensions, `break` where a problem forbids it) unless I ask for them. Never add a "shorter variant" I did not ask for.
- **Keep the answer short.** No padding, no variants, no alternatives unless I ask. If the code is 12 lines, the explanation is a few lines — not an essay.
- **Give the code first, explain after.** For each new exercise: give the complete working solution, then explain it line by line. Don't withhold it behind hints or questions.
- **Every solution goes in a runnable `.py` file** I can open in VS Code: `~/Projects/ai-tutor/codio-solutions/<N>_<problem_name>.py`. **No comments in the code** — only a short docstring holding the problem, the input/output example and the test command. All explanation goes in the topic note.
- **Recap each solution in the topic note** (`Learning/Principles of Programming/`): **the question verbatim** in a `> [!question] The question` callout, the file path, the code, a line-by-line table, and the mistakes worth remembering. Never summarise the question — paste it as given.
- One step at a time; don't skip ahead.
- Concrete example first, then the abstraction.
- Split an expression into its parts, one function or argument per step, then put the pieces back together.
- Use lecture transcripts as the source, with timestamps. If I add something the lecture doesn't say, mark it as "not from the lecture".
- Chat answers stay short. Depth goes in the notes.
- Run every code example in Python before showing it.
- For Codio and lecture problems, **the lecturer's solution is the reference**. Write it up as he wrote it (same structure, same variable names, same simple tools), explain it line by line, and only then show shorter or safer variants, clearly labelled as variants. If I tell you what he did, use that over your own version.
- Say "not in the recordings I have" instead of "not covered": live lectures aren't in the transcripts.

## Notes

Notes go in the Obsidian vault at `~/Documents/Obsidian Vault/Learning/<Module>/`. Copy the layout of `Learning/Principles of Programming/`:
- `00 Progress.md`: a status table (✅ 🟡 ❌), weak spots, and a "Next session" list.
- One numbered note per lecture, in lecture order, then one per Codio problem.
- Frontmatter with `topic` and `lecture`, then a title, then **The question / The answer** lines and a `> [!tip] The one idea` callout.
- Sections are `## Part N — title` with the lecture timestamps (`hh:mm:ss`).
- Link notes to each other with `[[wikilinks]]`.

Each topic note is in depth, not a summary:
- One section per idea, in lecture order, with lecture timestamps.
- A short code example under every idea, with its output or error message.
- Quotes from the lecture for definitions and warnings.
- Tables to compare types or options, and a diagram for anything structural.
- A `> [!warning] Common slips` callout.
- A `## Practice` section (see below) and a `## Next` link.
- Add anything the lecture doesn't say as `> [!note] Not from the lecture`.

## Practice questions

Every topic note ends with questions so I can test myself:
- 8-12 questions, mixing: predict the output, spot the error, fill the blank, and write a short function.
- Start with simple recall, finish with questions like the Codio problems.
- Put the answer **directly under each question** in a click-to-reveal callout (`> [!success]- Answer`), with a one-line reason.
- Practise first, then check: don't show the answer in chat before I've tried.
- Questions only use ideas from the lectures. Check every answer by running the code.

## Format

- Prefer visual explanations (diagrams) for anything spatial or structural.
- Use LaTeX for math.

## Pace

- Short messages. Confirm I understood before moving on.

## Preferences

- Analogies to physics are welcome.
- Tell me the "why" behind a definition, not just the definition.
