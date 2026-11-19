---
topic: "Principles of Programming: GitHub and Codio demonstration"
lecture: "Git(Hub) Codio Hands on Demo_default.mp4, 00:00:02–00:17:13"
source: "lectures/BUCI063H7/Git(Hub) Codio Hands on Demo_default.txt (embedded captions); selected video frames"
---
# GitHub and Codio demo

**The question:** How does the lecturer move between a GitHub repository and a working copy in Codio?
**The answer:** Clone the repository, edit files locally, inspect and stage changes, commit, then push; pull later to obtain remote changes.

> [!tip] The one idea
> A repository exists in two places in this demo. Always ask: **which copy changed, and which direction must the change travel?**

Builds on [[33 Version control Git and GitHub]]. Lesson: [[Worksheet 34 GitHub and Codio demo]]. **Source:** [timestamped captions](../../../lectures/BUCI063H7/Git%28Hub%29%20Codio%20Hands%20on%20Demo_default.txt). Captions are automatic; terms such as `git` and `pull` are often misrecognised. Selected video frames were sampled; no credentials from the video are reproduced here.

## Part 1 — Clone an existing repository (00:00:02–00:07:12)

The lecturer starts with a repository already on GitHub and uses a terminal in Codio as the local working environment. They copy the repository URL and run:

```text
git clone <repository-url>
```

`<repository-url>` is a placeholder, not text to type literally. Cloning creates a local directory containing the project and its Git history. The lecturer notes that `.git` is Git's internal directory; there is no need to edit it directly.

A private repository may require authentication. A **personal access token** is a credential that can be used in supported authentication flows; treat it like a password.

> [!warning] Credentials and old demonstrations
> The lecturer demonstrates a long-lived token and later a credential storage setting. Do not copy those choices blindly: token permissions and expiration should follow current GitHub and course guidance, and credentials must not be pasted into notes, messages or commits. The demonstrated Git `credential.helper store` saves credentials unencrypted on disk; don't enable it on this machine. Do not change authentication settings as part of this worksheet.

## Part 2 — Edit, inspect and stage (00:07:12–00:09:22)

After editing two files, the lecturer changes into the cloned directory and inspects the state:

```text
cd <repository-directory>
git status
```

`git status` reports the working tree and staging state. The demo then uses `git add .` to stage changes from the current directory. The dot matters: it is a broad selection, not the name of one particular file.

> [!note] Not from the lecture: safer local habit
> In an existing project, inspect the status and stage the specific intended files rather than blindly staging everything. For example, `git add -- notes.md` stages that path. This avoids accidentally including unrelated edits or sensitive files.

Example: `main.py` and `notes.md` are modified. If both are intended and both are staged, both changes can go into the next commit. If only `main.py` is intended, stage only that file.

## Part 3 — Commit locally, then push (00:09:22–00:12:52)

The lecturer creates a commit with a message and then pushes it:

```text
git commit -m "describe the change"
git push
```

The first command records the staged content in local history; the second attempts to send the new commits to the configured remote. A message tells a human what the snapshot represents. After pushing, the lecturer checks GitHub and inspects the commit history.

```text
edit → status → add → commit       push → GitHub
                    local history          remote history
```

A successful commit does not guarantee that a subsequent push succeeded. Read each command's result separately.

## Part 4 — Pull a change made elsewhere (00:12:52–00:17:13)

The lecturer changes a file on the GitHub website to simulate a collaborator's update. The local copy remains unchanged until they run:

```text
git pull
```

This obtains remote changes and integrates them into the local branch. The lecturer then checks that the new content is present. If local and remote changes conflict, the pull can stop for attention rather than completing cleanly.

> [!note] Not from the lecture: safety boundary
> Before pulling into a repository with local edits, inspect `git status`. If a pull fails or conflicts, stop and review rather than discarding edits or forcing a result. Do not practise these remote operations against a real project without permission.

> [!warning] Common slips
> - `git status` inspects; it does not stage or send changes.
> - `git add .` can include more than you intend, including files you did not mean to publish.
> - A commit is local until successfully pushed; a browser edit is remote until pulled locally.
> - A token is a secret. Do not reproduce the lecturer's authentication setup just because it appeared in an old video.
> - The lecturer's terminal is Codio; the same words “local repository” mean the copy inside that environment, not automatically your desktop's copy.

## Practice

1. What command checks the current repository state?
> [!success]- Answer
> `git status` reports changes and staging state.

2. What does `git clone <repository-url>` create?
> [!success]- Answer
> A local copy of the existing repository and its history.

3. In the demo, where is the local copy?
> [!success]- Answer
> In the Codio environment, not automatically on your desktop.

4. What does staging do before a commit?
> [!success]- Answer
> It selects the content to record in the next commit.

5. Why inspect before `git add .`?
> [!success]- Answer
> The dot can stage more changes than intended.

6. Does `git commit -m "message"` automatically update GitHub?
> [!success]- Answer
> No: it creates a local commit; pushing is separate.

7. Which operation sends your local commits to the remote?
> [!success]- Answer
> `git push`, assuming the remote and permissions are configured.

8. A collaborator changes the remote. Which operation brings those changes into your branch?
> [!success]- Answer
> `git pull`, provided it completes and any required integration succeeds.

9. Someone asks you to paste a personal access token into a worksheet. What should you do?
> [!success]- Answer
> Do not paste it: it is a credential and should remain secret.

10. A pull reports a conflict. Should you discard your work to make it pass?
> [!success]- Answer
> No: stop, preserve the edits and inspect the conflict before deciding how to proceed.

## Next

Work through [[Worksheet 34 GitHub and Codio demo]] without running remote commands. Return to [[33 Version control Git and GitHub]] for the local-versus-remote diagram.
