---
topic: "Principles of Programming: Extra features of classes"
lecture: "Extra features_default.mp4"
source: "lectures/BUCI063H7/Extra features_default.txt (embedded subtitles); slides checked against video frames"
---
# Extra features of classes

**The question:** What three small tools finish off the OOP topic: shared constants per class, a readable `print` of an object, and a "nothing here yet" value?

**The answer:** Class-wide constants (`ClassName.SPEED`), overriding `__str__` (inherited from the top class `object`), and `None`.

> [!tip] The one idea
> Every class quietly inherits from `object`, so every object already has a `__str__`. Print shows `<... object at 0x...>` until you override it with your own.

**Source:** [timestamped embedded subtitles](../../../lectures/BUCI063H7/Extra%20features_default.txt). Recording: `~/Downloads/Extra features_default.mp4` (10 min 56 s, three slides). Captions have recognition errors ("SDR" = `__str__`, "Keith" is the employee object `keith`). Code below follows the slides. Outputs were run locally.

> [!note] Read after the others
> This lecture assumes [[42 Inheritance]] and [[43 Polymorphism]] (the `Employee` / `TeachingEmployee` classes and "subclass"). The examples add a tiny `Employee` class for you to run; the lecture shows only fragments.

## Part 1 — Class-wide constants (00:00:00–00:02:50)

**Plain words first:** a *class-wide constant* is a variable written once inside the class body, shared by every object of that class, and written in capitals by convention. The lecture says that "Python doesn't really have constants" (00:00:15–00:00:32): nothing stops you changing it. By convention you just don't.

**Why:** a normal global (`SPEED = 1.6`) is visible to the whole program. Sometimes the constant belongs to one class only, and a different class wants a different value under the same name (00:02:28–00:02:41).

Slide (00:01:36–00:02:08):

```python
class FastLunarLander:
    SPEED = 3.2
    def distance_travelled_in(self, time):
        return FastLunarLander.SPEED * time

class SlowLunarLander:
    SPEED = 1.6
    def distance_travelled_in(self, time):
        return SlowLunarLander.SPEED * time
```

```python
print(FastLunarLander.SPEED, SlowLunarLander.SPEED)
print(FastLunarLander().distance_travelled_in(10))
print(SlowLunarLander().distance_travelled_in(10))
```

Output:
```text
3.2 1.6
32.0
16.0
```

Same name `SPEED`, two different values, kept apart by the class name in front: `FastLunarLander.SPEED` and `SlowLunarLander.SPEED` are "distinct constant values" (slide).

```text
           FastLunarLander            SlowLunarLander
          ┌───────────────┐          ┌───────────────┐
          │ SPEED  →  3.2 │          │ SPEED  →  1.6 │
          └───────────────┘          └───────────────┘
 every Fast object sees 3.2     every Slow object sees 1.6
```

| | Global constant | Class-wide constant |
|---|---|---|
| Written | top of file | inside `class`, no `self.` |
| Read as | `SPEED` | `ClassName.SPEED` |
| Visible to | whole program | named through its class |
| Enforced? | no | no (convention only) |

> [!note] Not from the lecture
> Because nothing is enforced, `SlowLunarLander.SPEED = 9` is legal and silently changes every later call (with `time = 10` the slow lander then gives `90`, not `16.0`). That is why the lecture says not to change them after setting.

## Part 2 — The universal superclass `object` and `__str__` (00:02:50–00:08:05)

**Plain words first:** a *superclass* is a class another class builds on. Python has one at the very top, called `object`, and **every** class inherits from it automatically (00:03:05–00:03:27). These two headers mean the same thing (slide):

```python
class Employee:
    ...
class Employee(object):
    ...
```

**Why it matters:** `object` hands every class some ready-made methods. The important one here is `__str__`, which "returns a string representation of an object", used most of all when printing (00:03:57–00:04:17).

Existing example, a list is itself a class (00:04:17–00:05:07):

```python
lst1 = list([1, 2, 3])
print(lst1)
print(lst1.__str__())
```
```text
[1, 2, 3]
[1, 2, 3]
```

`print(lst1)` is the same as `print(lst1.__str__())` (the lecture corrects its own slide here at 00:05:01: it should be `lst1`). The nice-looking `[1, 2, 3]` is made by the list class's own `__str__`.

**The problem** (00:05:07–00:05:48): `print` on our own object finds only the version inherited from `object`:

```python
class Employee:
    def __init__(self, nm, prnum):
        self._name = nm
        self._payrollNum = prnum
        self._salary = 0
        self._department = None

keith = Employee("Keith", 1234)
print(keith)
```
```text
<__main__.Employee object at 0x7f5887190ad0>
```
"This information is clearly not very useful" (00:05:39). The slide shows `<filename.Employee object at 0xb7498d2c>`; the hex number is a memory address and changes every run (see [[39 Object memory]]).

**The fix: override** (00:06:05–00:07:20). *Overriding* means writing a method with the same name in your own class; yours is found first, so it replaces the inherited one. Slide:

```python
class Employee:
    ...
    def __str__(self):
        s = self._name + ": " + self._payrollNum + ", " + self._salary + "."
        return s
```
(`...` is the constructor.) Running my version with the number made into a string:

```python
class Employee:
    def __init__(self, nm, prnum):
        self._name = nm
        self._payrollNum = prnum
        self._salary = 0
        self._department = None
    def __str__(self):
        s = self._name + ": " + str(self._payrollNum) + ", " + str(self._salary) + "."
        return s

keith = Employee("Keith", 1234)
print(keith)
print(keith.__str__())
```
```text
Keith: 1234, 0.
Keith: 1234, 0.
```

Why it works, in the lecturer's words (00:07:31–00:08:05): this is "the overriding of the method `__str__` that was defined in the top level class `object`", possible "because every user defined class in Python is a subclass of the top level class `object`".

```text
        object          ← has __str__  (prints "<... object at 0x...>")
          ▲
          │ inherits (automatic)
       Employee         ← your __str__ here is found first → used by print
          ▲
        keith
```

Same pattern as [[40 Overloading]]: a fixed double-underscore name hooks into normal Python syntax (`==` → `__eq__`, `print(...)` → `__str__`).

> [!warning] `__str__` must build a string
> The slide adds `self._payrollNum` and `self._salary` straight onto text. That works only if they are already strings. With an integer salary it fails (checked):
> ```text
> TypeError: can only concatenate str (not "int") to str
> ```
> and returning a non-string fails too: `TypeError: __str__ returned non-string (type int)`. Wrapping a number in `str(...)` is the fix. *Not from the lecture; the slide assumes string values.*

## Part 3 — The `None` reference (00:08:05–00:10:52)

**Plain words first:** `None` is Python's built-in "no value yet" marker. Use it as a placeholder when you must give a variable something but the real value does not exist yet.

**Why:** a constructor must give every state variable a starting value ([[37 Constructors and self]]; slide: "a constructor needs to assign some values to **all** state variables", 00:08:16–00:08:31). Starting values so far:

| Variable | Type | Placeholder used |
|---|---|---|
| `_salary` | integer | `0` (00:08:38) |
| `_department` | string | `"N/A"` (00:08:49) |
| `_department` | list of names | `[]` (00:09:11–00:09:28) |
| `_department` | object of another class (`Department`) not created yet | **`None`** (00:09:28–00:10:23) |

Question from the slide: "If `_department` is a complex class, which dummy value can we use?" Answer: `self._department = None` — "the concrete object that we want to put here does not exist yet" (00:10:14–00:10:23).

```python
class Employee:
    def __init__(self, nm, prnum):
        self._name = nm
        self._payrollNum = prnum
        self._salary = 0
        self._department = None

keith = Employee("Keith", 1234)
print(keith._department)
```
```text
None
```

Not limited to classes: "you could use it anywhere in your program" for any new variable whose value you do not know yet (00:10:37–00:10:52).

> [!note] Not from the lecture
> `None` has no methods or attributes. Using it like a real object fails: `None.upper()` gives `AttributeError: 'NoneType' object has no attribute 'upper'`. Test with `x is None` before use. The lecture shows only the assignment.

> [!warning] Common slips
> `SPEED` inside a method without `ClassName.` in front gives `NameError`; the slide writes `FastLunarLander.SPEED`. Writing `none` or `NONE` (it is `None`, capital N). Forgetting `return` in `__str__`, or printing inside it instead of returning. Thinking a class constant is truly locked: Python does not enforce it. Expecting `print(obj)` to be readable without defining `__str__`.

## Practice

> [!note] Not from the lecture
> New revision questions using the lecture's ideas. Answers were run in Python. Questions 4 onwards use the `FastLunarLander`, `SlowLunarLander` and `Employee` classes above unless they say otherwise.

**1. Does Python enforce class-wide constants?**

> [!success]- Answer
> No. "Python doesn't really have constants" (00:00:15–00:00:32); capitals and not changing them are only a convention.

**2. What is the name of the top-level class every class inherits from?**

> [!success]- Answer
> `object`. The inheritance is automatic, so `class Employee:` and `class Employee(object):` mean the same.

**3. Which method is used when you call `print` on an object?**

> [!success]- Answer
> `__str__`. It returns the string that gets printed.

**4. Predict the output.**

```python
print(FastLunarLander.SPEED)
print(SlowLunarLander.SPEED)
```

> [!success]- Answer
> ```text
> 3.2
> 1.6
> ```
> Same name, but each class has its own value.

**5. Predict the output.**

```python
print(FastLunarLander().distance_travelled_in(10))
```

> [!success]- Answer
> `32.0`. It returns `FastLunarLander.SPEED * time`, so `3.2 * 10`.

**6. Spot the error: this `FastLunarLander` method gives `NameError`. Why?**

```python
def distance_travelled_in(self, time):
    return SPEED * time
```

> [!success]- Answer
> `SPEED` lives inside the class, not at the top of the program. Write `FastLunarLander.SPEED`, as on the slide.

**7. What does this print with no `__str__` written (the first `Employee` above)?**

```python
keith = Employee("Keith", 1234)
print(keith)
```

> [!success]- Answer
> Something like `<__main__.Employee object at 0x7f5887190ad0>`: the inherited `__str__` shows the class and a memory address (the address differs each run).

**8. Predict the output with the overriding `__str__` from Part 2.**

```python
keith = Employee("Keith", 1234)
print(keith)
```

> [!success]- Answer
> `Keith: 1234, 0.` — `print` finds your `__str__` first and uses what it returns.

**9. Fill the blank: give `_manager` a starting value when no manager object exists yet.**

```python
self._manager = ______
```

> [!success]- Answer
> `None`. It is the dummy value for "the object does not exist yet".

**10. Spot the error: this `__str__` is broken. What happens and how do you fix it?**

```python
def __str__(self):
    print(self._name)
```

> [!success]- Answer
> It returns `None` instead of a string, so `print(obj)` raises `TypeError: __str__ returned non-string (type NoneType)`. Fix: `return self._name`.

**11. Write `__str__` for a `Point` class with `_x` and `_y` that prints like `(3, 4)`.**

> [!success]- Answer
> ```python
> def __str__(self):
>     return "(" + str(self._x) + ", " + str(self._y) + ")"
> ```
> The numbers need `str(...)` so they can be joined with text. For `_x = 3`, `_y = 4` it gives `(3, 4)`.

**12. A `Student` has `_name` and `_tutor`, where the tutor is an `Employee` assigned later. Write the constructor.**

> [!success]- Answer
> ```python
> def __init__(self, nm):
>     self._name = nm
>     self._tutor = None
> ```
> Every state variable gets a value; `None` stands in for the tutor object until it exists.

## Next
Previous: [[43 Polymorphism]]. Back to the OOP route in [[41 Objects and classes teaching prep]]; this note extends [[37 Constructors and self]] (`None`) and [[40 Overloading]] (special method names).
