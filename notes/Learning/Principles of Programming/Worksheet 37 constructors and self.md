---
topic: "Practice: constructors and self"
lecture: "37 Constructors and self"
---
# Worksheet 37 — constructors and self

> [!question] Pinned problem
> Trace the program below one line at a time. Predict first; leave unknown cells as `?`. Use the class in [[37 Constructors and self]]. No learner answers have been recorded yet.

```python
a = CashRegister()
b = CashRegister()
b.addItem(7)
a.copy(b)
b.addItem(2)
```

## Trace

| Stop | Your prediction |
|---|---|
| After both constructor calls | a: count ?, total ?; b: count ?, total ? |
| After `b.addItem(7)` | a: count ?, total ?; b: count ?, total ? |
| During `a.copy(b)` | self = ?; other = ?; source = ?; destination = ? |
| After `b.addItem(2)` | a: count ?, total ?; b: count ?, total ? |

## Explain and build

1. Why does the initialised class not need a separate `clear()` before its first addition?

   **Your answer:** ?

2. Fill the first parameter in `def addItem(___, price):` and explain who supplies it.

   **Your answer:** ?

3. Inside a method, compare `itemCount = 0` with `self._itemCount = 0`. Which survives as register state?

   **Your answer:** ?

4. The slide checks `tot <= 100` before adding. At current total 100 with new price 5, what happens?

   **Your answer:** ?

5. Write `empty(self)` to return whether the receiving register has zero items.

   **Your answer:** ?

## Check after trying

Use the reveal-answer practice in the linked revision note after your attempt. A completed worksheet is not evidence of understanding until you can explain a fresh case without the answers.
