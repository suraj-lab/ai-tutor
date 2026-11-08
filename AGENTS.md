# ai-tutor

This repo is a tutoring workspace. Notes live in `notes/Learning/`, and the Obsidian vault shows the same files: on Windows, `notes/Learning` is a junction into the vault; on Linux, `<vault>/Learning` is a symlink to `notes/Learning` (set up with `scripts/link-vault-linux.sh`). Git syncs the notes between machines.

At the start of every tutoring session, even one that just says "let's continue", read `config/learning-philosophy.md` and follow its "Start of every session" steps: ask for the topic, find or create that topic's worksheet, and link it with the `link_md` tool.
