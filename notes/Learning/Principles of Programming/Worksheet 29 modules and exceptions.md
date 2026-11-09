---
topic: "Modules and exceptions: lesson worksheet"
lecture: "Modules and exceptions_default.mp4; 00:05:37 for the first call trace"
---
# Worksheet 29: modules and exceptions

> [!question] The problem
> Follow an argument into a function and its result back to the caller. Then follow an exception instead of a normal return.

Revision: [[29 Modules and exceptions]]. Our first focus is the call trace, because placing your `ship_type` code was easier once the caller and function body were separated. We will not assume that a passing check proves you understand this flow.

## Part 1 — Which function name exists? (00:02:00–00:05:37)

1. Compare `import math` with `from math import sqrt`. Write a square-root call that belongs with each form and explain the difference. ?

## Part 2 — One concrete call (00:05:37–00:07:20)

The lecturer's module, `testmodule.py`:

```python
def my_add(a, b):
    return a + b
```

A separate caller file:

```python
from testmodule import my_add
x = 3
y = 4
answer = my_add(x, y)
print(answer)
```

2. Before running it, what value do you expect `answer` to receive? Why? ?
3. Complete the trace. Distinguish names in the caller from names inside the function.

| Moment | Caller `x` | Caller `y` | Function `a` | Function `b` | Returned value / caller `answer` |
|---|---|---|---|---|---|
| Before call | 3 | 4 | not active | not active | not assigned |
| Enter function | ? | ? | ? | ? | ? |
| Evaluate return expression | ? | ? | ? | ? | ? |
| Back in caller | ? | ? | function finished | function finished | ? |

> [!hint]- If the names seem disconnected
> Draw two areas, “caller” and “inside my_add”. Put the supplied values on arrows entering the function. Put the returned value on an arrow going back. Reuse the box format from [[Worksheet 26 functions and memory]].

4. Where should a test call live: in the caller file, or inside `my_add` before its return? Explain what a self-call would do in that position. ?

## Part 3 — When normal calculation fails (00:09:26–00:15:59)

5. In the square-root example, compare inputs `"9"`, `"-5"`, and `"letters"`. For each, identify the first operation that cannot finish normally, if any. ?
6. With the demonstrated `try`/`except`, which lines run after that failure? Does handling it automatically ask the user to retry? ?

## Part 4 — Who signals an error? (00:15:59–00:19:49)

7. Trace the lecturer's `my_factorial` for `5`, `-10` and `0`. Distinguish a returned value from a raised exception; do not replace the lecturer's contract with the mathematical definition. ?
8. Explain what `raise` does that `return` does not. Then describe a small non-project error case you could handle without hiding unrelated bugs. ?

## Transfer to the current Battleships function

For a test that supplies a ship tuple, map the caller's supplied value to the parameter `ship`, then to the returned type string. Draw it before changing any more code. Diagram: ?

Do not add modules, random placement or exception wrappers to your game for this exercise. The goal is to understand the existing call boundary.

## Session record

- My call-and-return explanation: ?
- What I predicted before testing: ?
- Actual behaviour: ?
- Point still unclear: ?

## Next

[[Worksheet 30 type hints]], or apply the trace in [[Worksheet Battleships 01 ship_type]].
