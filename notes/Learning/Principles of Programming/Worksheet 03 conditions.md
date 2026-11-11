---
topic: Principles of Programming (BUCI063H7), 03 Conditions, worksheet
lecture: "~/ai-tutor/lectures/BUCI063H7/Programming with conditions_default.txt"
---
# Worksheet: conditions

Keep this note open beside the chat. Fill in the `?` cells yourself. Method: [[03 Conditions]].

## The program (stays here, no scrolling)

```python
x = int(input())
if x > 0:
    print("big")
print("done")
```

The indented line is the **body** of the `if`. It runs only when the condition is true. The line `print("done")` is not indented, so it runs every time.

## Step 1: predict the output for each input
| Typed | Output (predict) | Output (run) |
|---|---|---|
| `3` | `big`, then `done` | ? |
| `-2` | `done` | ? |
| `0` | ? | ? |

## Step 2: which lines run?
For `-2`, the condition `x > 0` is ?. So the body ? runs, and `print("done")` ?.

> [!success]- Answer (open after Step 2)
> `3`: `big`, then `done`. `-2`: only `done`, because `-2 > 0` is False and the body is skipped. `0`: only `done`, because `0 > 0` is False. The unindented line always runs.


I've linked the worksheet, **Worksheet 03 conditions**, in the same Principles folder.

Here's the program:

```python
x = int(input())
if x > 0:
    print("big")
print("done")
```

If you type `-2`, what does it print?

---
---


Yes, `>` means greater than. So the question is whether −2 is greater than 0. Is it?

---
---


Correct. The `if` body is skipped, and the unindented line still runs, so only `done` prints.

What prints if you type `3`?

---
---


Look at the last line of the program. Is `print("done")` inside the `if`?

---
---


Yes, it's outside the `if`, so it runs whether or not the body does. For `3`, what prints in total?

---
---


Next is `else`. Here's the same program with an `else` branch:

```python
x = int(input())
if x > 0:
    print("big")
else:
    print("not big")
```

If you type `0`, what prints?

---
---


You're right that `=>` isn't the operator. Python writes "greater than or equal" as `>=`. This program uses `>`, though, so it doesn't include 0.

Is 0 greater than 0? And so what prints for `0`?

---
---


Correct. 0 is not greater than 0, so the `else` branch runs and prints `not big`.

Now `elif`. Here's a third version:

```python
x = int(input())
if x > 0:
    print("big")
elif x == 0:
    print("zero")
else:
    print("small")
```

What prints for `0`, and what prints for `-2`?

---
---


Both are right. `-2` isn't greater than 0 and isn't equal to 0, so it falls through to `else`.

Why does the `elif` line use `==` and not `=`?

---
---


The progress note is updated. 03 is partly done. Do you want to write an `if`/`elif`/`else` yourself now, or move to 05 Functions?

---
---


I've made the practice file at `~/ai-tutor/practice/03_sign.py` (`C:\Users\suraj\ai-tutor\practice\03_sign.py` on Windows). It has the task in the docstring and the first line already written.

To write it in VS Code, open that file with File → Open File, or open the `ai-tutor` folder. Then add the `if`/`elif`/`else` under `x = int(input())`. Test it in VS Code's terminal with `python 03_sign.py`, and type `5`, `0` and `-3`.

I haven't committed this file, because it's practice, not a solution. When you're done, send me what you wrote and I'll check it.

---
---


Yes, that's the key point. A separate VS Code chat extension wouldn't use your pi setup. It wouldn't have your skills (`teach`, `quiz`), the `link_md` tool that links the worksheet, your model setup, or the start-of-session steps in `AGENTS.md`. The pi terminal keeps all of those.

So the bridge is the closest fit. It keeps pi as the chat and only adds the editor context. Running `pi` in VS Code's terminal already gives you everything else, so you could stop there. I haven't checked other chat extensions in detail, so I can't say how they'd handle your settings.

For now, I'd leave it: use `pi` in VS Code's terminal and write `03_sign.py` in the editor. If you want the bridge later, say so and I'll install it.

---
---


Your VS Code user settings only set a theme, so there's nothing to undo there. My plan for the display is to put the fixes in the **workspace** (`ai-tutor/.vscode/settings.json`), which only affects VS Code when this folder is open:

- `terminal.integrated.env.windows: { "PI_CLEAR_ON_SHRINK": "1" }` turns on pi's clear-on-shrink fix, only in VS Code's terminal for `ai-tutor`. Your `~/.pi` settings stay as they are.
- I'll wait for the researcher's results before adding anything about GPU rendering, so I only use settings with a source.

While the workflow runs, you can try the Check loop:

1. In VS Code, open the `ai-tutor` folder, then `practice/03_sign/main.py`.
2. Under `x = int(input())`, write the `if`/`elif`/`else` that prints `positive`, `zero` or `negative`.
3. Press **Ctrl+Shift+B** to see Codio-style PASS/FAIL for 5 cases.

When you're done, just say "checked", and I'll read the results from `practice/.last-check.json`. You won't need to paste anything.

---
---


It's off for `ai-tutor` only. I've added `ai-tutor/.vscode/settings.json` with:

```json
{
  "chat.disableAIFeatures": true,
  "editor.inlineSuggest.enabled": false
}
```

- **What it does:** turns off and hides VS Code's built-in AI (Copilot chat and the grey inline suggestions) whenever the `ai-tutor` folder is open. Other folders keep it, and your user settings are unchanged.
- **To check:** reload VS Code (Ctrl+Shift+P → "Developer: Reload Window"), open `practice/03_sign/main.py` and start typing. No grey suggestions should appear.
- **Still on:** Pylance's normal completion list (variable names, `print`, and so on). It isn't AI; it only lists names that already exist, a bit like Codio's editor. If you want it off too for practice, I can add that.

I'll go back to the extension review now. The two packages are already downloaded to a temp folder.

---
---


I've added the display fix to `ai-tutor/.vscode/settings.json`. VS Code's terminal now starts pi with `PI_CLEAR_ON_SHRINK=1` whenever this folder is open. That's pi's documented setting for clearing leftover rows when the screen content gets shorter. The pi docs don't say it fixes VS Code glitches specifically, so it's a test.

**To try it:**
1. Reload VS Code (Ctrl+Shift+P → **Developer: Reload Window**). If VS Code asks whether to trust the folder or allow its terminal settings, say yes.
2. Open a **new** terminal (`` Ctrl+` ``). Terminals that were already open don't get the setting.
3. Check that it's set: `echo $env:PI_CLEAR_ON_SHRINK` should print `1`.
4. Run `pi` and use it for a while. If the glitches are gone, we're done. If not, tell me what you see (overlapping text, a stuck view, or flicker), and the next step is VV Pi Agent.

**The Check loop is ready to try in the same window:** open `practice/03_sign/main.py`, write the `if`/`elif`/`else`, and press **Ctrl+Shift+B**.

**Not committed yet:** `practice/`, `.vscode/` and the `.gitignore` change. They're setup files rather than session notes, so I left them for you to decide. Should I commit and push them?

---
---


Your study progress is saved and pushed. The repo is clean and in sync at `a0652e3`.

**What I pushed:**
- `d84aba7`: the Principles of Programming notes, now in git for the first time. That's all 26 notes, today's two worksheets, and the progress note, which now says programming practice happens in VS Code.
- `a0652e3`: the VS Code setup. That's the Check loop in `practice/`, the Ctrl+Shift+B task, AI turned off, the pi display fix, and an updated `AGENTS.md` so future sessions know how it works.

**One thing I changed to get there:** before today, only Analytical Foundations was in git. Principles of Programming lived only in the Obsidian vault. I added a junction for it in `notes/Learning/`, the same way Analytical is linked, so nothing in the vault was moved. **SLEs is still vault-only**, and I can link it the same way if you want.

**In VS Code:** open the `ai-tutor` folder, reload the window, open a new terminal and run `pi`. When the session starts, choose Principles of Programming, then open `practice/03_sign/main.py`, write your `if`/`elif`/`else`, and press **Ctrl+Shift+B**. If the display still glitches, tell me what you see, and the next step is VV Pi Agent.

---
---
