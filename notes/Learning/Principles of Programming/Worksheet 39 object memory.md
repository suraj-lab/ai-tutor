---
topic: "Practice: object memory"
lecture: "39 Object memory"
---
# Worksheet 39 — object memory

> [!question] Pinned problem
> Trace the program below one line at a time. Predict first; leave unknown cells as `?`. Use the class in [[39 Object memory]]. No learner answers have been recorded yet.

```python
a = CashRegister()
b = CashRegister()
a.addItem(5)
b.addItem(5)
x = a == b
y = a.isEqual(b)
```

Use the class with `isEqual`, but **without `__eq__`**. The full starting class is in [[37 Constructors and self]]; add only the `isEqual` method from note 39.

## Trace

| Stop | Your prediction |
|---|---|
| Objects created | number of register objects ? |
| After both additions | a: count ?, total ?; b: count ?, total ? |
| Default comparison, no `__eq__` | x = ?; why? ? |
| Explicit state comparison | y = ?; which attributes checked? ? |

## Explain and build

1. Draw two arrows for the pinned program. Do they lead to one box or two?

   **Your answer:** ?

2. Start fresh with `a = CashRegister(); b = a`. How many register objects are there now?

   **Your answer:** ?

3. In the original two-object case, add a zero-priced item only to b. Predict `a.isEqual(b)` and explain.

   **Your answer:** ?

4. Can two registers have equal totals but unequal counts? Give prices that demonstrate it.

   **Your answer:** ?

5. Write `same_total(a, b)` using getters. Explain why it is weaker than `isEqual`.

   **Your answer:** ?

## Check after trying

Use the reveal-answer practice in the linked revision note after your attempt. A completed worksheet is not evidence of understanding until you can explain a fresh case without the answers.
