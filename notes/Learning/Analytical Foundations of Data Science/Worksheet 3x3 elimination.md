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

|                                  | $x_1$ | $x_2$ | $x_3$ | $=$ |
| -------------------------------- | ----- | ----- | ----- | --- |
| 3 × E3                           | 6     | 9     | 3     | 21  |
| 2 × E1                           | 6     | 2     | 4     | 6   |
| **3×E3 − 2×E1** (call it **R3**) | 0     | 7     | -1    | 15  |

## Step 3: two equations, two unknowns
Copy R2 and R3 here, then remove $x_2$ or $x_3$ using the same move.

| | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|
| R2 | −3 | −3 | −3 |
| R3 | 7 | −1 | 15 |
| 3 × R3 | 21 | −3 | 45 |
| **3×R3 − R2** | 24 | 0 | 48 |

The $x_3$ column cancels. $24x_2 = 48$, so $x_2 = 2$.

## Step 4: back-substitute, answer with labels
$x_3 = -1$: from R2, $-6 - 3x_3 = -3$, so $-3x_3 = 3$.
$x_2 = 2$: from $24x_2 = 48$.
$x_1 = 1$: from E1, $3x_1 + 2 + 2(-1) = 3$, so $3x_1 = 3$.

## Step 5: check in all three equations
| Equation | Left side with your numbers | Should equal |
|---|---|---|
| E1 | $3(1) + 2 + 2(-1) = 3$ | 3 |
| E2 | $6(1) - 2 + (-1) = 3$ | 3 |
| E3 | $2(1) + 3(2) + (-1) = 7$ | 7 |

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


Today's progress is saved and pushed.

**Today**
- The 3×3 reduction we left open last time is solved and checked: $(1.875,\ -0.25,\ 4)$.
- The new unannounced 3×3 is paused. E2 is reduced to $-3x_2 - 3x_3 = -3$.
- Your learning philosophy is rewritten and now covers every subject, with the start- and end-of-session steps.
- I can now link the worksheet myself (the `link_md` tool), and git keeps your notes in sync between the laptop and arch.

**Next time**
- The session starts with `git pull`, then I ask which topic you want.
- If you choose the 3×3, it resumes at Step 2 of [[Worksheet 3x3 elimination]]: multiply E3 (2, 3, 1, 7) by 3.

**On arch, when the desktop is on:**
```bash
cd ~/ai-tutor && git pull && scripts/link-vault-linux.sh
cd ~/.pi && git pull
```
Then run `/reload` in pi.

Good work today.

---
---


The worksheet is linked. In Obsidian, open **Learning → Analytical Foundations of Data Science → Worksheet 3x3 elimination**.

The system, with E3 and E1 as the two rows we're working on:

| | $x_1$ | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|---|
| E1 | 3 | 1 | 2 | 3 |
| E3 | 2 | 3 | 1 | 7 |

We want the same $x_1$ number in both rows, and 6 works. Multiply E3 by 3 to get 6, and multiply E1 by 2 to get 6.

**First piece:** multiply every number in E3 (2, 3, 1, 7) by 3. What's the new row?

You can fill in the "3 × E3" row in the worksheet and send it with `/sd`, or type the four numbers here.

---
---


Your 3 × E3 row is correct: 6, 9, 3, 21.

Next is the 2 × E1 row. Here is E1 again:

| | $x_1$ | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|---|
| E1 | 3 | 1 | 2 | 3 |

Start with the $x_1$ column only: what is 2 × 3?

---
---


Yes, 6. Now the $x_2$ column: E1 has 1 in front of $x_2$, so what is 2 × 1?

Current state in the worksheet:

| | $x_1$ | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|---|
| 3 × E3 | 6 | 9 | 3 | 21 |
| 2 × E1 | 6 | ? | ? | ? |

---
---


Yes, 2 × E1 is 6, 2, 4, 6. The $x_1$ column of R3 is 6 − 6 = 0, so $x_1$ is gone.

Now the $x_2$ column: what is 9 − 2?

---
---


All four numbers in R3 are right: 9 − 2 = 7, 3 − 4 = −1, 21 − 6 = 15. So R3 says $7x_2 - x_3 = 15$, with $x_1$ gone.

Step 3 is two equations with two unknowns. Here are the current rows:

| | $x_2$ | $x_3$ | $=$ |
|---|---|---|---|
| R2 | −3 | −3 | −3 |
| R3 | 7 | −1 | 15 |

We'll remove $x_3$, because R3 has −1 there. What number times −1 gives −3, the $x_3$ number in R2? Use that to multiply R3.

---
---


Not quite. Check it with a number: what is −1 × (−3)?

---
---


Yes, −1 × (−3) = 3, so −3 is the wrong multiplier. Try the other way: what is −1 × 3?

---
---


Yes, −1 × 3 = −3, so the multiplier is **3**. Multiply R3 by 3, and the $x_3$ number becomes −3, the same as R2.

Start with the $x_2$ column: what is 3 × 7?

---
---


Yes, 21. Next, the $x_3$ column: what is 3 × (−1)?

---
---


Yes, −3. The $=$ column is the last one: what is 3 × 15?

---
---


Yes, 45. Now subtract R2 from the new row, $3 \times$R3 − R2. Start with the $x_2$ column: what is 21 − (−3)?

---
---


Yes, 24. Next, the $x_3$ column: what is −3 − (−3)?

---
---


Yes, 0, so $x_3$ is gone. Last column: what is 45 − (−3)?

---
---


Yes, 48. The new row is 0, 24, 0, 48, which says $24x_2 = 48$.

Solve it: what is $x_2$?

---
---


Yes, $x_2 = 2$. Now use R2, $-3x_2 - 3x_3 = -3$, to find $x_3$. Put in $x_2 = 2$: $-6 - 3x_3 = -3$.

To get $-3x_3$ alone, add 6 to both sides. What is $-3x_3$ then?

---
---


Yes, $-3x_3 = 3$. Divide both sides by −3: what is $x_3$?

---
---


Yes, $x_3 = -1$. Now E1 gives $x_1$: $3x_1 + x_2 + 2x_3 = 3$. Put in $x_2 = 2$ and $x_3 = -1$.

What is $2 + 2 \times (-1)$?

---
---


Yes, 0. So E1 now says $3x_1 + 0 = 3$. What is $x_1$?

---
---


Yes, $x_1 = 1$. So the answer is $x_1 = 1$, $x_2 = 2$, $x_3 = -1$.

Step 5 is checking all three equations. Start with E3, $2x_1 + 3x_2 + x_3 = 7$. What is $2(1) + 3(2) + (-1)$?

---
---


I've filled in Steps 2 to 4 in the worksheet. Step 5 is still blank, because you haven't checked the answer yet. The rows are now there too.

Back to the check. E3 is $2x_1 + 3x_2 + x_3 = 7$, with $x_1 = 1$, $x_2 = 2$, $x_3 = -1$. What is $2(1) + 3(2) + (-1)$?

---
---


E3 checks out: $2(1) + 3(2) + (-1) = 7$.

Next is E2, $6x_1 - x_2 + x_3 = 3$. What is $6(1) - 2 + (-1)$?

---
---


Not quite. Do it in two steps: what is 6 − 2?

---
---


Yes, 4. Now add the last term: what is 4 + (−1)?

---
---


E2 checks: $6(1) - 2 + (-1) = 3$.

Last one is E1, $3x_1 + x_2 + 2x_3 = 3$. What is $3(1) + 2 + 2(-1)$?

---
---
