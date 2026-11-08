---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 2.1, elimination worksheet
lecture: "~/ai-tutor/lectures/BUCI091H7/21-SLEs_default.txt"
---
# Worksheet: 3×3 elimination

Keep this note open beside the chat. Fill in the `?` cells yourself, then send your edits with `/sd`. Method: [[04 Systems of linear equations]].

## The system (stays here, no scrolling)

| Name | $x_1$ | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|---|
| E1 | 3 | 1 | 2 | 3 |
| E2 | 6 | −1 | 1 | 3 |
| E3 | 2 | 3 | 1 | 7 |

Each number in the table is **the number in front of** that letter. "$-x_2$" means the number is $-1$.

## The move, in plain words
1. Pick two equations.
2. Multiply them so the **$x_1$ numbers are the same**. Ask "3 times what gives 6?" rather than a formula.
3. Subtract one from the other, **one column at a time**. The $x_1$ column becomes 0.

> [!note] Not from the lecture
> To avoid fractions, you can multiply **both** equations. The lecture allows it: multiplying an equation by a non-zero number doesn't change the solutions (00:25:14).

## Step 1: remove $x_1$ from E2 (done in session 5)
3 times **2** gives 6, so subtract 2 × E1 from E2.

| | $x_1$ | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|---|
| E2 | 6 | −1 | 1 | 3 |
| 2 × E1 | 6 | 2 | 4 | 6 |
| **E2 − 2×E1** (call it **R2**) | 0 | −3 | −3 | −3 |

## Step 2: remove $x_1$ from E3, whole numbers only
E1 has 3, E3 has 2. Both become 6: multiply E3 by 3 and E1 by 2.

| | $x_1$ | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|---|
| 3 × E3 | ? | ? | ? | ? |
| 2 × E1 | ? | ? | ? | ? |
| **3×E3 − 2×E1** (call it **R3**) | 0 | ? | ? | ? |

## Step 3: two equations, two unknowns
Copy R2 and R3 here, then remove $x_2$ or $x_3$ using the same move.

| | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|
| R2 | −3 | −3 | −3 |
| R3 | ? | ? | ? |
| ? | | | |

## Step 4: back-substitute, answer with labels
$x_3 = ?$, $x_2 = ?$, $x_1 = ?$

## Step 5: check in all three equations
| Equation | Left side with your numbers | Should equal |
|---|---|---|
| E1 | ? | 3 |
| E2 | ? | 3 |
| E3 | ? | 7 |

> [!success]- Answer (open only after Step 5)
> $x_1 = 1$, $x_2 = 2$, $x_3 = -1$. R3 is $7x_2 - x_3 = 15$. R2 divided by $-3$ is $x_2 + x_3 = 1$. Adding them gives $8x_2 = 16$.


The worksheet is linked. In Obsidian, open **Learning → Analytical Foundations of Data Science → Worksheet 3x3 elimination**. My replies will appear there too.

Here's the system again:

| | $x_1$ | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|---|
| E1 | 3 | 1 | 2 | 3 |
| E3 | 2 | 3 | 1 | 7 |

We're removing $x_1$ from E3, and we'll stay with whole numbers. The $x_1$ numbers are 3 and 2, and both can become 6. E3 becomes 6 if you multiply it by 3, and E1 becomes 6 if you multiply it by 2.

**First piece:** multiply every number in E3 by 3. What do you get for $x_1$, $x_2$, $x_3$ and $=$?

You can fill in the "3 × E3" row in the worksheet and send it with `/sd`, or just type the four numbers here.

---
---


I committed and pushed both repos, and each is in sync with its remote.

**ai-tutor**, commit `8b5db07`:
- `AGENTS.md` (new)
- `config/learning-philosophy.md` (the steps to run at the start of each session)
- `Worksheet 3x3 elimination.md` (now includes my last reply, which the link added)

**pi-dev-config** (`~/.pi`), commit `10e5b2a`:
- Only `agent/extensions/md-link.ts`, which has the `link_md` tool and the fix for my in-between messages.
- **I left out the 16 other uncommitted changes in that repo,** including `settings.json`, `models.json`, `mcp.json` and some agents and skills files. They predate today, and `mcp.json` or `models.json` may hold keys, so I didn't want to commit them without checking with you.
- **`md-link.ts.bak` is still there and untracked.** The commit already lets you undo the change, so the backup isn't needed anymore. Should I delete it?

Back to the worksheet: multiply each number in E3 (2, 3, 1, 7) by 3. What's the new row?

---
---


It mostly works the same, with one real difference: where the notes live. I haven't looked at the desktop itself, so the points below come from the two repos.

## What carries over after a `git pull`

| Piece | On arch |
|---|---|
| `link_md` tool | ✅ It's in `pi-dev-config`, so `git pull` in `~/.pi` and then `/reload` loads it. Path handling uses Node's `path` module, so `/` paths and `~/...` both work. |
| `ai-tutor/AGENTS.md` and the start-of-session steps | ✅ After `git pull` in `~/ai-tutor`, pi loads them when started from that folder. |
| Worksheet path | ✅ It's relative (`notes/Learning/...`), so it works on both machines. |
| Quiz tool, skills | ✅ Already shared through the repo. |

One assumption: `md-link.ts` now imports `typebox`, as `quiz.ts` already does. If the quiz works on arch, this will too.

## The difference: notes on arch aren't in a vault

- On Windows, `notes/Learning` is a **junction** into your Obsidian vault, so the repo and the vault are the same files.
- Git can't store a junction, so it stored the files as an **ordinary folder**. On arch, `~/ai-tutor/notes/Learning` is a plain copy, not connected to any vault.
- When I link a worksheet on arch, my replies go into that repo copy. You'll only see them in Obsidian if Obsidian on arch opens that folder.
- `core-plugins.json` shows Obsidian Sync enabled. If arch also has a synced vault, there are **two copies** kept in sync two different ways (git and Obsidian Sync). Studying on one machine and then the other can then produce conflicts or overwritten progress.

## Options to fix it on arch

1. **Make arch match Windows:** replace `~/ai-tutor/notes/Learning` with a symlink to the arch vault's `Learning` folder. Git then sees the same files on both machines, and Obsidian Sync carries edits between them. This is the cleanest if arch already has the vault.
2. **Open the repo folder as the vault on arch:** in Obsidian, choose "Open folder as vault" on `~/ai-tutor/notes`. Git alone syncs it, so you'd need to pull before a session and push after.

Either way, the rule is **pull at the start, commit and push at the end**. Otherwise `00 Progress.md` on the two machines will drift apart.

Should I add "pull at the start, push at the end" to the session steps? And do you want to do option 1 on arch? For option 1, I'd need you to tell me where the vault is on that machine, or run `ls ~/Documents` there. The arch desktop is a remote machine, so I won't change anything on it without your go-ahead.

---
---


I've added the pull and push steps, and prepared the arch setup so it's ready to run once the desktop is on.

**1. Session steps** (`config/learning-philosophy.md`)
- **Step 0:** run `git pull` in `~/ai-tutor` before anything else. If it fails or conflicts, I stop and tell you rather than fixing it myself.
- **Step 6:** at the end, commit and push the session's note changes with a message like `YYYY-MM-DD progress: <topic>`. You've made this a standing instruction, so I won't ask each time. I'll only commit files the session changed; anything else that's modified I'll point out.

**2. The arch setup is the reverse of Windows.** On Windows, the repo folder points into the vault. On Linux that would break: git doesn't follow symlinks, so it would treat all your notes as deleted. So on arch, the repo keeps the real files and the vault's `Learning` folder points into the repo. Obsidian and git still see the same files.

**3. New script `scripts/link-vault-linux.sh`** does this on arch. It never deletes or moves anything:
- **No vault yet:** it creates the folder and the link, then tells you to open it in Obsidian.
- **Already linked:** it does nothing.
- **Vault has its own `Learning` folder:** it leaves it alone, lists how it differs from the repo copy, and stops so you can merge.

I ran these cases with test folders here. The "already linked" case couldn't be checked on Windows, because Git Bash copies instead of linking. It needs one real run on arch.

**When the desktop is on, run:**
```bash
cd ~/ai-tutor && git pull && scripts/link-vault-linux.sh
```
If your vault isn't at `~/Documents/Obsidian Vault`, pass its path as the first argument.

I also updated `AGENTS.md` to describe both setups. Your vault has no Obsidian Sync config, so git is the only thing keeping the two machines in sync. That's why the pull and push steps matter.

**Not committed yet:** `AGENTS.md`, `learning-philosophy.md`, the new script, and the worksheet (my replies added to it during this session). Arch only gets the script after these are pushed. Shall I commit and push them?

---
---


I committed and pushed `f091c85` to `origin/main`, and your working tree is clean. It includes all four files: `AGENTS.md`, `learning-philosophy.md`, `scripts/link-vault-linux.sh` and the worksheet. The script is saved as executable, so it will run directly on arch.

**When the desktop is on:**
```bash
cd ~/ai-tutor && git pull && scripts/link-vault-linux.sh
cd ~/.pi && git pull        # brings the link_md tool
```
Then run `/reload` in pi.

The 3×3 is still paused at Step 2. To carry on, multiply E3 (2, 3, 1, 7) by 3 and send me the new row.

---
---
