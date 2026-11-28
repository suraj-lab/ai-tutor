---
topic: "Practice: objects and classes"
lecture: "36 Objects and classes"
---
# Worksheet 36 — objects and classes

> [!question] Pinned problem
> Trace the program below one line at a time. Predict first; leave unknown cells as `?`. Use the class in [[36 Objects and classes]]. No learner answers have been recorded yet.

```python
r = CashRegister()
r.clear()
r.addItem(4)
r.addItem(6)
n = r.getCount()
t = r.getTotal()
```

Use the first lecture’s version **without `__init__`**; the explicit `clear()` is intentional.

## Trace

| Stop | Your prediction |
|---|---|
| After `clear()` | r: count ?; total ? |
| After `addItem(4)` | r: count ?; total ? |
| After `addItem(6)` | r: count ?; total ? |
| After the getters | n = ?; t = ?; r changed? ? |

## Explain and build

1. Which name in the pinned code names the blueprint, and which refers to one register?

   **Your answer:** ?

2. Which calls change state and which return information?

   **Your answer:** ?

3. Create a second register, clear it and add price 3. Does r change? Predict before running.

   **Your answer:** ?

4. Using the first lecture’s class without `__init__`, what fails if `clear()` is omitted?

   **Your answer:** ?

5. Write `two_items(r)` to add 3 and 7 and return the total. Use a fresh, cleared register.

   **Your answer:** ?

## Check after trying

Use the reveal-answer practice in the linked revision note after your attempt. A completed worksheet is not evidence of understanding until you can explain a fresh case without the answers.


Created in **Principles of Programming**:
- Five lecture notes, numbered **36–40**
- Five practice worksheets
- A five-lesson teaching plan
- **40 practice questions** with revealable answers

Checked 46 code examples/answers. Everything is marked **prepared, not yet taught**.

Open **41 Objects and classes teaching prep** for the overview, or the linked **Worksheet 36 objects and classes** to begin.

Reviewed subtitles and selected video frames, not continuous playback. Independent review was unavailable; your existing changes were preserved.

---
---


No—the new notes are still uncommitted and haven’t been pushed.

Shall I commit and push only the new Python materials and progress update, leaving your other changes untouched?

---
---


Committed and pushed to `origin/main`: **`40d4b70`** — Python OOP lecture notes, worksheets and lessons.

Unrelated changes were left untouched and uncommitted.

---
---
