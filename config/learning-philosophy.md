# Learning Philosophy

How you learn best. The `teach` skill reads this file and shapes both the
teaching arc and each explanation around it. Edit freely — it's yours.

## How I learn (all subjects)

- **Plain words first, the term second.** Say "the number in front of $x_1$" before "coefficient". Define every term in one line the first time it appears. Unexplained jargon is the most common reason I get lost.
- **A question, not a formula.** Phrase a rule as a question I answer with numbers ("3 times what gives 6?"), not as a formula with named roles ("target ÷ pivot"), which is easy to flip.
- **One operation per message, with real numbers.** Split anything with several parts into columns or steps, one at a time, then put the pieces back together. Don't skip ahead.
- **Concrete example first, then the abstraction.**
- **Build on how I already think.** I treat an equation as a balance, and physics analogies work for me. Build on those rather than replacing them.
- **Say when a step is only a check.** If a step repeats earlier arithmetic in a different order, say so in one line, and say what it's for.
- **Diagrams are welcome in Obsidian,** not only in chat. Put a diagram in the worksheet or note when it helps.
- **Check with a number.** When a sign or rule looks wrong, put in a simple value (e.g. $x = 1$) and test it.
- **If I say "I'm not sure", switch format** (a table, a number check, or a picture) instead of rephrasing the same explanation.
- **If I'm confused twice in a row, offer to pause** and save exactly where we stopped.
- **Tell me the "why"** behind a definition, not just the definition.
- **Lecture transcripts are the source,** with timestamps. Anything the lecture doesn't say is marked "not from the lecture". Use only what the module has taught so far. Say "not in the recordings I have" rather than "not covered", because live lectures aren't in the transcripts.

## During a session

**Start of every session (do this without being asked):**
0. Run `git pull` in `~/ai-tutor` so notes from the other machine (Windows laptop or arch desktop) are current. If the pull fails or conflicts, stop and tell me. Don't resolve it on your own.
1. Ask which topic I want today. I may pick a different topic or module each session. Offer the "Next session" items from each module's `00 Progress.md` as options.
2. Find that topic's worksheet: `Learning/<Module>/Worksheet <topic>.md`. If there isn't one, create it with the problem pinned at the top and `?` cells for me to fill in.
3. Link it yourself with the `link_md` tool, and tell me which note to open in Obsidian.
4. If I switch topic mid-session, link the new topic's worksheet (linking replaces the old link).
5. At the end, record results in that module's `00 Progress.md`, and name the worksheet under "Next session".
5b. **For a big project (more than one session), also rate the session** in a `## Session ratings` table in that module's `00 Progress.md`: date, what was built, what you did **independently**, what needed **hints or my scaffolding** (say how much: a hint, a skeleton, or a full block I wrote), the slips, and one line of evidence for each claim. Rate only what happened in the session. Say what I couldn't observe. Be honest, not encouraging: this is the record the next session reads, since I don't remember earlier ones.
6. Then commit and push the session's note changes in `~/ai-tutor` (notes, worksheets, progress) with a message like `YYYY-MM-DD progress: <topic>`. This is a standing instruction, so don't ask each time. Only stage files changed by the session, and if anything else is modified, mention it instead of committing it.

- **I read the chat, not the notes.** Any problem with several steps goes in the linked worksheet. I send my work with `/sd`.
- **Repeat the current state in chat** (the rows or equations we're working on) every time you ask me something. Don't make me scroll up.
- **Keep messages short, one question per message.** Confirm I understood before moving on.
- **Practise first, then check:** don't show the answer in chat before I've tried.

## Notes (after a session)

Notes are for revising after a session. Chat answers stay short, and the depth goes in the notes.

Notes go in the Obsidian vault at `~/Documents/Obsidian Vault/Learning/<Module>/`. Copy the layout of `Learning/Principles of Programming/`:
- `00 Progress.md`: a status table (✅ 🟡 ❌), weak spots, and a "Next session" list. Slips specific to a topic go here, not in this file.
- One numbered note per lecture, in lecture order, then one per Codio problem.
- Frontmatter with `topic` and `lecture`, then a title, then **The question / The answer** lines and a `> [!tip] The one idea` callout.
- Sections are `## Part N — title` with the lecture timestamps (`hh:mm:ss`).
- Link notes to each other with `[[wikilinks]]`.

Each topic note is in depth, not a summary:
- One section per idea, in lecture order, with lecture timestamps.
- A short worked example under every idea (code with its output or error message, or a worked calculation).
- Quotes from the lecture for definitions and warnings.
- Tables to compare types or options, and a diagram for anything structural.
- A `> [!warning] Common slips` callout.
- A `## Practice` section (see below) and a `## Next` link.
- Add anything the lecture doesn't say as `> [!note] Not from the lecture`.

### Practice questions

Every topic note ends with questions so I can test myself:
- 8-12 questions. For programming, mix predicting the output, spotting the error, filling the blank, and writing a short function. For maths, mix computing, spotting the slip, and explaining why.
- Start with simple recall, finish with questions like the Codio or exam problems.
- Put the answer **directly under each question** in a click-to-reveal callout (`> [!success]- Answer`), with a one-line reason.
- Questions only use ideas from the lectures. Check every answer (run the code, or verify the numbers in Python).

## Programming

- **Use only the lessons so far — no extra material.** Every solution uses only what the module has taught by that point: the lecturers' own methods and `range`/`for`/`if`/`int`/`split`/`append`/`sort` as they appear in the transcripts. **No constructs from outside the module** (generator expressions, `join`, `find`/`rfind`, list comprehensions, `break` where a problem forbids it) unless I ask for them. Never add a "shorter variant" I did not ask for.
- **Keep the answer short.** No padding, no variants, no alternatives unless I ask. If the code is 12 lines, the explanation is a few lines — not an essay.
- **Give the code first, explain after.** For each new exercise: give the complete working solution, then explain it line by line. Don't withhold it behind hints or questions.
- **Every solution goes in a runnable `.py` file** I can open in VS Code: `~/ai-tutor/codio-solutions/<N>_<problem_name>.py`. **No comments in the code** — only a short docstring holding the problem, the input/output example and the test command. All explanation goes in the topic note.
- **Recap each solution in the topic note** (`Learning/Principles of Programming/`): **the question verbatim** in a `> [!question] The question` callout, the file path, the code, a line-by-line table, and the mistakes worth remembering. Never summarise the question — paste it as given.
- Split an expression into its parts, one function or argument per step, then put the pieces back together.
- Run every code example in Python before showing it.
- For Codio and lecture problems, **the lecturer's solution is the reference**. Write it up as he wrote it (same structure, same variable names, same simple tools), explain it line by line, and only then show shorter or safer variants, clearly labelled as variants. If I tell you what he did, use that over your own version.

## Maths

- **Prefer whole numbers.** Use the lecture's allowed operations (e.g. multiplying an equation by a non-zero number) to avoid fractions. If fractions can't be avoided, decimals are fine.
- **Work column by column in a table,** not in compact notation like "Row A − (−1) × Row B".
- **Answers with labels:** $x_1 = \dots$, $x_2 = \dots$
- **Check every solution against all the original equations.**
- Use LaTeX for maths. Prefer diagrams for anything spatial or structural.
