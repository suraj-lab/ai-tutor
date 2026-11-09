---
topic: "Principles of Programming: Type hints basics"
lecture: "Type hints basics_default.mp4, 00:00:02–00:09:59"
source: "lectures/BUCI063H7/Type hints basics_default.txt; annotations and mypy command checked against video frames"
---
# Type hints basics

**The question:** how can we state the types we intend to use and spot inconsistencies before running a program?

**The answer:** write type hints on variables, parameters and return values. A separate checking tool can compare your code with them. Hints do not convert values or automatically enforce argument types at runtime.

> [!tip] The one idea
> An intended type and an actual value are separate things. `age: int` expresses an intention; `int(text)` performs a conversion.

Built from [[01 Simple data types]], [[02 Variables, assignment, input and output]], [[05 Functions]], and [[29 Modules and exceptions]]. Lesson: [[Worksheet 30 type hints]]. Use the contract distinction alongside the rest of your course knowledge.

**Source:** [timestamped subtitles](../../../lectures/BUCI063H7/Type%20hints%20basics_default.txt). Recording: `/home/suraj/Downloads/Type hints basics_default.mp4`. The captions repeatedly mishear “type hints” and `mypy`; spellings here were checked on screen. `mypy` is not installed locally, so its diagnostics below are reported from the lecture, not claimed as a local tool run.

## Part 1 — Why describe types? (00:00:17–00:02:18)

Python determines the types of values as the program runs. A **type hint**, also called an annotation, states an intended type for readers and tools. The lecturer calls this **metadata**: information about the code.

> “Identify potential problems and inconsistencies” — 00:01:50.

A **static checker** examines code without running the program's normal operations. That differs from a runtime exception, which happens while an operation executes. The lecturer demonstrates the separate command `mypy filename.py`.

```text
source code + hints ──► static checker ──► possible type inconsistencies
        │
        └─────────────► Python execution ──► values, output, possible exceptions
```

The checker can help before a bad call runs. It does not replace runtime behaviour tests, nor does adding a hint make an invalid operation valid.

## Part 2 — Variable annotations versus conversion (00:02:24–00:07:17)

The lecturer starts with a name and age input, then declares their intended types using a colon. This is the corrected-input version of that example:

```python
name: str
age: int
name = input("What is your name? ")
age = int(input("What is your age? "))
print("Name is ", name)
print("Age is ", age)
```

For input `Richard`, then `45`, the stored values are a string and an integer. The conversion comes from `int(...)`, not from `age: int`.

| Code piece | What it does |
|---|---|
| `name: str` | State an intended string type. |
| `age: int` | State an intended integer type. |
| `input(...)` | Return text. |
| `int(...)` | Try to convert a value to an integer; invalid text can raise `ValueError`. |

At 00:04:47 the lecturer removes the conversion. This reduced example makes the resulting issue visible without interactive input:

```python
age: int
age = "45"
print(type(age))
```

Output: `<class 'str'>`. The annotation has not turned `"45"` into 45. Attempting `age + 1` at this point raises `TypeError`, because it tries to add a string and an integer.

> [!note] Not from the lecture: adapted example
> The fixed string replaces the lecturer's keyboard input so you can inspect the same issue directly. `type(...)`, also demonstrated in the Files recording, displays the actual type; it is not a conversion.

### What the lecturer's checker reports (00:05:54–00:07:17)

On screen, `mypy hints0.py` reports that an expression has type `str` while a variable has type `int`. After removing the annotation, the lecturer also shows a diagnostic for adding `str` and `int`.

This is a checker reporting an inconsistency, not Python enforcing an annotation. We have not installed or run `mypy` for this session; you need not install it to understand the distinction.

## Part 3 — Function inputs and returns (00:07:17–00:08:50)

The lecturer annotates the earlier factorial example. The displayed implementation here has the multiplication loop and annotations, without the earlier negative-input guard:

```python
def my_factorial(n: int) -> int:
    product = 1
    for i in range(1, n + 1):
        product *= i
    return product

print(my_factorial(5))
```

Output: `120`.

| Piece | Plain-language meaning |
|---|---|
| `n: int` | The caller should supply an integer for `n`. |
| `-> int` | The function should return an integer. |
| `return product` | Actually send the computed value back. |

The arrow does **not** return anything. It describes the intended return type. A function still needs its return statement when a result is required.

The lecturer then passes a string to `my_factorial`. On screen, `mypy fibb.py` reports an incompatible argument type: `str` where `int` was expected. The filename does not change the fact that the shown function is factorial. When executed, a bad string argument can fail in the arithmetic instead; the annotation itself is not an automatic gate.

## Part 4 — Contracts and the project (00:08:50–00:09:59)

A **contract** says what input a function expects and what result it promises. This term is our plain-language label for the assignment's required input/output specification.

At 00:09:16 the lecturer connects type hints to coursework function definitions. For Battleships, read each required argument and return type before choosing an operation. A function that should return a ship tuple has not met that requirement by returning the type string instead.

> [!note] Not from the lecture: Battleships boundary
> Use the guide's exact signatures and data types. Do not add annotations or redesign the ship representation merely to practise this lecture. We can reason about types in a table while keeping the required code unchanged. Compound ship/fleet annotations are not taught in this recording; we will not introduce them here.

> [!warning] Common slips
> Treating an annotation as conversion; thinking an arrow returns a value; expecting Python to reject a wrong argument solely because of a hint; believing a static checker proves game logic correct. These are different checks.

## Practice

1. What does `age: int` state?
> [!success]- Answer
> An intended type for `age`; it does not supply or convert a value.

2. After `age: int` and `age = "45"`, what is the actual type of `age` at runtime?
> [!success]- Answer
> `str`. The assigned value is a string.

3. Which operation turns the text `"45"` into the integer 45?
> [!success]- Answer
> `int("45")`; this is conversion, not annotation.

4. Does `int("Richard")` succeed because its result is assigned to an annotated integer variable?
> [!success]- Answer
> No. The conversion raises `ValueError`; the annotation cannot fix the text.

5. What does `-> int` describe in the factorial definition?
> [!success]- Answer
> The intended return type, not the returned value and not the action of returning.

6. If you remove the return statement from the factorial function but retain `-> int`, does the arrow return `product`?
> [!success]- Answer
> No. The call finishes with `None`; an annotation does not execute a return.

7. A function is annotated to receive `int`. Can the Python call still enter its body with a string argument?
> [!success]- Answer
> Yes. Type hints do not by themselves enforce runtime argument checks; operations in the body may then fail.

8. If `mypy` finds no type inconsistency, does that prove that a game follows its placement rules?
> [!success]- Answer
> No. Correct types do not establish correct game logic; behaviour still needs checking.

## Next

[[Worksheet 30 type hints]]. Return to the current exercise when its input and result types make sense; no new project feature is required.
