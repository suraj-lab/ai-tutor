---
topic: "Principles of Programming: version control, Git and GitHub"
lecture: "Version control_ Git and GiHub_default_6847d691.mp4, 00:00:11–00:09:50"
source: "lectures/BUCI063H7/Version control_ Git and GiHub_default_6847d691.txt (embedded captions)"
---
# Version control, Git and GitHub

**The question:** How can we record useful versions of a project and share changes with another machine or person?
**The answer:** Git records selected project states locally; a remote repository such as one hosted on GitHub lets people exchange commits.

> [!tip] The one idea
> **Save locally, then share:** a commit records a snapshot in your local repository. It does not automatically push it to GitHub.

Lesson: [[Worksheet 33 Git and GitHub]]. Demo: [[34 GitHub and Codio demo]]. **Source:** [timestamped captions](../../../lectures/BUCI063H7/Version%20control_%20Git%20and%20GiHub_default_6847d691.txt). The recording is audio with captions. Automatic captions frequently mishear Git as “get” and commit as “comment”; the terms below correct those errors.

## Part 1 — Why keep history? (00:00:11–00:02:28)

A **version control system** keeps a record of changes to a project and supports collaboration. You can inspect earlier project states, see the recorded author of a change and work with other people's changes.

The lecturer describes a **distributed** system: each working copy normally has a local repository with the history it has received. You can edit and commit without an internet connection; exchanging changes with a remote needs access to that remote.

Example: edit `main.py` on a laptop, make a commit offline, and later push it to a shared remote. The other computer does not receive it merely because the laptop committed it.

## Part 2 — Snapshots and commits (00:02:48–00:05:16)

A **snapshot** records a project state at a chosen point. A **commit** records a snapshot in the repository's history. A commit message describes the change so a person can recognise it later.

```text
commit A: function handles 1 case
        ↓
commit B: function handles 2 cases
```

The lecturer says you choose when to make a snapshot rather than recording every single line as a separate commit. For example, commit a completed small feature with a message describing that feature.

## Part 3 — Stage, then commit (00:05:16–00:06:31)

**Staging** selects content for the next commit. The lecturer says you can think of it as “marking a file for the next commit” (00:05:37). A **repository** holds the project's recorded history as well as the information Git needs to manage it.

```text
edit working files → stage chosen changes → commit locally
```

Example: edit both `main.py` and `notes.md`, but stage only `main.py`. The next commit contains the staged change to `main.py`, not the unstaged edit to `notes.md`.

> [!note] Not from the lecture: staging precision
> Git records the content staged at the time of staging. If you edit the file again afterwards, the later edit is not automatically part of that staged snapshot; stage again if that later edit belongs in the commit.

## Part 4 — Local repository and remote (00:06:22–00:09:46)

A **remote** is another repository you can exchange changes with, often hosted on a server. Git is the version-control software; GitHub is one hosting service for Git repositories. They are not interchangeable names.

| Action | Direction or purpose | Example |
|---|---|---|
| **Clone** | Obtain a local copy of an existing repository and its history. | Start work on a new machine. |
| **Push** | Send local commits to a remote. | Share today's local commit. |
| **Pull** | Bring remote changes into the local working branch. | Get a collaborator's published change. |

```text
local files → stage → local commit → push → remote repository
local working branch ←──────── pull ─────── remote repository
```

A remote can be behind your local repository if you have not pushed, or your local copy can be behind it if you have not pulled the other person's changes.

> [!warning] Common slips
> - Saving a file is not the same as staging or committing it.
> - A local commit is not a push; GitHub may still show the previous state.
> - Pull and push point in opposite directions. A pull can require integration and can conflict with local work; don't treat it as a harmless overwrite.
> - A Git repository and a GitHub account are different things.

## Practice

1. Why keep version history?
> [!success]- Answer
> It lets you inspect recorded past states and understand changes.

2. What is a commit?
> [!success]- Answer
> A recorded snapshot in a repository's history.

3. What is staging for?
> [!success]- Answer
> It selects content for the next commit.

4. Can you make a local commit without an internet connection?
> [!success]- Answer
> Yes: the local repository records it without contacting GitHub.

5. Does committing automatically push to GitHub?
> [!success]- Answer
> No: pushing is a separate operation.

6. You want to send a local commit to a remote. Push or pull?
> [!success]- Answer
> Push sends local commits to the remote.

7. You want remote changes in your local branch. Push or pull?
> [!success]- Answer
> Pull brings remote changes into the local branch, subject to any integration needed.

8. What does clone do when starting from an existing remote repository?
> [!success]- Answer
> It creates a local copy and obtains the repository's history.

9. You stage one file and leave another edit unstaged. Is the unstaged edit included in that commit?
> [!success]- Answer
> No: the commit records the staged content, not that unstaged edit.

10. Why might two machines show different versions of the project?
> [!success]- Answer
> A commit may not have been pushed yet, or the other machine may not have pulled the remote changes.

## Next

Follow the commands and their safety boundaries in [[34 GitHub and Codio demo]], or trace the directions in [[Worksheet 33 Git and GitHub]].
