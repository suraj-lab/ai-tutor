---
topic: "Type hints basics: lesson worksheet"
lecture: "Type hints basics_default.mp4; 00:04:20 for variable syntax, 00:07:17 for functions"
---
# Worksheet 30: type hints

> [!question] The problem
> Separate an intended type, an actual value and an operation that converts a value. Read function input and return types without treating annotations as executable checks.

Revision note: [[30 Type hints basics]]. No new software is required for the predictions. `mypy` is not installed here; we will distinguish lecture demonstrations from local runtime checks.

## Part 1 — What actually changes a value? (00:02:24–00:05:54)

```python
age: int
age = "45"
```

1. What value and actual Python type does `age` have after these lines? What does the annotation express instead? ?
2. What happens if the next expression is `age + 1`? Name the operation that would be needed before this could become numeric addition. ?
3. If the text were `"Richard"`, would adding the annotation make numeric conversion succeed? Why? ?

## Part 2 — What is the function promising? (00:07:17–00:08:50)

```python
def my_factorial(n: int) -> int:
    product = 1
    for i in range(1, n + 1):
        product *= i
    return product
```

4. In plain words, explain `n: int`, `-> int`, and `return product` separately. ?
5. If you removed only `return product`, would `-> int` still send back the computed number? Predict the actual result of a call. ?
6. If a caller supplies a string, does the annotation alone prevent Python from entering the function? Separate that question from whether the arithmetic succeeds. ?

> [!hint]- If the arrow looks like an action
> Compare a label on a box with placing an object inside the box. Which part describes the promised result, and which line actually sends a result back?

## Part 3 — Two kinds of checking (00:05:54, 00:09:03)

7. What can the lecturer's static checker report before normal execution? What still needs a behaviour test even after types are consistent? ?
8. In Battleships, why are “a ship tuple” and “the ship's type string” different promised return values? Use the guide to describe the difference without implementing another function. ?

## Connect to the current function

For `ship_type`, fill in the contract using words rather than adding annotations to the required code:

| What arrives? | What leaves? | Which part of the incoming data is relevant? |
|---|---|---|
| ? | ? | ? |

The guide remains authoritative. Compound ship/fleet type annotations are not introduced in this recording and are not needed to complete this table.

## Session record

- Intended type versus actual value: ?
- My explanation of the arrow versus return: ?
- Prediction checked at runtime: ?
- What a passing check does not prove: ?

## Next

Return to your current exercise when you can distinguish its supplied data and promised result. Future project implementations remain your own.
