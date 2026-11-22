---
topic: "Practice: encapsulation"
lecture: "38 Encapsulation"
---
# Worksheet 38 — encapsulation

> [!question] Pinned problem
> Trace the program below one line at a time. Predict first; leave unknown cells as `?`. Use the class in [[38 Encapsulation]]. No learner answers have been recorded yet.

```python
r = CashRegister()
r.addItem(5)
x = r.getTotal()
r._totalPrice = 999
```

## Trace

| Stop | Your prediction |
|---|---|
| After creation | count ?; total ? |
| After `addItem(5)` | count ?; total ? |
| After `x = r.getTotal()` | x ?; count ?; total ? |
| After the direct assignment | count ?; total ?; intended interface used? ? |

## Explain and build

1. Does the leading underscore prevent the pinned assignment, or ask the caller not to do it?

   **Your answer:** ?

2. Why does the last line make the total stop matching the added prices?

   **Your answer:** ?

3. Use a public method to reset both attributes. Do not directly assign either one.

   **Your answer:** ?

4. Does this class automatically reject negative prices? Point to the code that decides your answer.

   **Your answer:** ?

5. Write `report(r)` returning the count and total through getters only.

   **Your answer:** ?

## Check after trying

Use the reveal-answer practice in the linked revision note after your attempt. A completed worksheet is not evidence of understanding until you can explain a fresh case without the answers.
