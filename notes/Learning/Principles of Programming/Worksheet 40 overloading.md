---
topic: "Practice: overloading"
lecture: "40 Overloading"
---
# Worksheet 40 — overloading

> [!question] Pinned problem
> Trace the program below one line at a time. Predict first; leave unknown cells as `?`. Use the class in [[40 Overloading]]. No learner answers have been recorded yet.

```python
a = CashRegister()
b = CashRegister()
x = a == b
a.addItem(5)
y = a == b
b.addItem(5)
z = a == b
```

Use the complete class **with `__eq__`** in note 40.

## Trace

| Stop | Your prediction |
|---|---|
| After creation | a state ?; b state ? |
| First equality | x = ? |
| Only a gets an item | y = ? |
| Both have received price 5 | z = ?; number of objects still ? |

## Explain and build

1. For `a == b`, which values correspond to `self` and `y` in the displayed `__eq__`?

   **Your answer:** ?

2. If the method were named only `isEqual`, would `==` use it automatically?

   **Your answer:** ?

3. Fill the method names corresponding to `items[2]`, `s + t` and `str(label)`.

   **Your answer:** ?

4. Predict `3.0.is_integer()` conceptually using `x = 3.0; x.is_integer()`. Has x become an int?

   **Your answer:** ?

5. Write `same_registers(a, b)` using the overloaded equality operator.

   **Your answer:** ?

## Check after trying

Use the reveal-answer practice in the linked revision note after your attempt. A completed worksheet is not evidence of understanding until you can explain a fresh case without the answers.
