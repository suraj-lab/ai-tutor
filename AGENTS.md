# ai-tutor

This repo is a tutoring workspace. Notes live in `notes/Learning/`, and the Obsidian vault shows the same files: on Windows, each module folder in `notes/Learning/` is a junction to the same folder in `<vault>/Learning/` (Analytical Foundations of Data Science, Principles of Programming; a new module needs its own junction, or its notes stay out of git); on Linux, `<vault>/Learning` is a symlink to `notes/Learning` (set up with `scripts/link-vault-linux.sh`). Git syncs the notes between machines.

At the start of every tutoring session, even one that just says "let's continue", read `config/learning-philosophy.md` and follow its "Start of every session" steps: ask for the topic, find or create that topic's worksheet, and link it with the `link_md` tool.

Programming practice runs in VS Code. Each exercise is a folder in `practice/` with `task.md`, the learner's `main.py` and `cases.json`. Ctrl+Shift+B runs `practice/check.py`, which prints Codio-style PASS/FAIL and writes `practice/.last-check.json` (gitignored). When the learner says they've checked, read that file rather than asking them to paste output. Never write the learner's `main.py` for them.
