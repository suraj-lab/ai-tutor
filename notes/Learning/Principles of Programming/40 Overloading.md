---
topic: "Principles of Programming: Overloading"
lecture: "Overloading_default.mp4"
source: "lectures/BUCI063H7/Overloading_default.txt; selected displayed code checked against video frames"
---
# Overloading

**The question:** How can `a == b` use our chosen meaning of equal registers?

**The answer:** Define the special method `__eq__` in the class so equality compares the count and total.

> [!tip] The one idea
> Special method names connect familiar Python syntax to a class’s behaviour.

**Source:** [timestamped embedded subtitles](../../../lectures/BUCI063H7/Overloading_default.txt). Recording: `~/Downloads/Overloading_default.mp4`. Captions contain recognition errors; identifiers below follow the displayed code. Examples with smaller numbers and the practice questions are adaptations, not verbatim lecture exercises. Prepared, not yet taught.

**Lesson worksheet:** [[Worksheet 40 overloading]].

## Part 1 — From a named method to the equality operator (00:00:00–00:03:22)

**Operator overloading** means giving an operator, such as `==`, behaviour for objects of your class. The lecture takes the body of `isEqual` from [[39 Object memory]] and changes the method name to `__eq__`. The slide names its second parameter `y`.

Use this complete class for the examples and practice questions:

```python
class CashRegister:
    def __init__(self):
        self._itemCount = 0
        self._totalPrice = 0.0

    def clear(self):
        self._itemCount = 0
        self._totalPrice = 0.0

    def addItem(self, price):
        self._itemCount = self._itemCount + 1
        self._totalPrice = self._totalPrice + price

    def getTotal(self):
        return self._totalPrice

    def getCount(self):
        return self._itemCount
    def __eq__(self, y):
        if self._itemCount == y._itemCount and self._totalPrice == y._totalPrice:
            return True
        else:
            return False
```

Runs without output.

```python
a = CashRegister()
b = CashRegister()
print(a == b)
a.addItem(5)
print(a == b)
b.addItem(5)
print(a == b)
```

Output/error:
```text
True
False
True
```

The expected result changes with the state, even though these are still two separate objects. For the register-to-register examples here, think of `a == b` as asking `a.__eq__(b)`: `self` is a, `y` is b. The method returns `True` only when both attributes match.

> [!note] Not from the lecture — scope of the simple method
> This lecture implementation assumes the other operand is another register. It is not a general-purpose comparison with arbitrary types. The full Python equality protocol has additional behaviour; the direct-call picture here is only for these same-class examples.

## Part 2 — Other operations have special method names (00:03:22–00:04:39)

The lecture's table lists operations and their methods. Each method has a required name and call shape; some also require a particular return type.

| Familiar operation | Method name | Meaning |
|---|---|---|
| `a + b` | `__add__(self, other)` | Addition or concatenation |
| `a - b` | `__sub__(self, other)` | Subtraction |
| `a * b` | `__mul__(self, other)` | Multiplication |
| `a / b` | `__truediv__(self, other)` | True division |
| `a // b` | `__floordiv__(self, other)` | Floor division |
| `a % b` | `__mod__(self, other)` | Remainder |
| `a == b` | `__eq__(self, other)` | Equality |
| `abs(a)` | `__abs__(self)` | Absolute value |
| `int(a)` / `float(a)` | `__int__(self)` / `__float__(self)` | Numeric conversion |
| `str(a)` | `__str__(self)` | String conversion |

These names do **not** mean the cash register above implements every operation. Only equality has been added to it.

> [!note] Not from the lecture — slide correction
> The displayed table associates `str(x)` with `__repr__`; Python's direct hook for `str(x)` is `__str__`. `__repr__` is the hook for `repr(x)` and can serve as the default fallback when no custom `__str__` is supplied. The following adapted example shows the correct direct hook.

```python
class Label:
    def __str__(self):
        return "cash register"

label = Label()
print(str(label))
```

Output/error:
```text
cash register
```

Unlike the Boolean result chosen for register equality, `__str__` must return a string.

## Part 3 — Lists already use objects and methods (00:04:43–00:07:07)

The slide compares `list([1, 2, 3])` with bracket notation and shows `append`. Its later list has values `[4, 5, 6]`: the two notations create lists, but those two particular slides do not contain equal data. These adapted lines use matching values so the relationship is clear.

```python
a = list([1, 2, 3])
b = [1, 2, 3]
print(a == b)
a.append(4)
print(a)
print(a[2], a.__getitem__(2))
```

Output/error:
```text
True
[1, 2, 3, 4]
3 3
```

`__getitem__` is the method corresponding to reading a selected position. Position 2 means the third item; indexing starts at zero. Ordinary bracket notation remains the clearest way to write this in normal code.

## Part 4 — Strings, integers and floats also have methods (00:07:07–00:09:15)

The lecturer's final slide shows that string concatenation and integer addition can also be expressed through `__add__`. A float has the method `is_integer()` to test whether its value has no fractional part.

```python
s = str("abc")
t = "def"
print(s + t)
print(s.__add__(t))
a = 3
print(a + 2, a.__add__(2))
x = 3.0
y = 3.5
print(x.is_integer(), y.is_integer())
```

Output/error:
```text
abcdef
abcdef
5 5
True False
```

`3.0` is still a float even though `is_integer()` returns `True`; the method checks the value, not whether the object has become an `int`. This adds detail to the earlier memory lesson: integers and floats are objects too, even when a simplified diagram draws their values directly in boxes.

> [!warning] Common slips
> `__eq__` has two underscores on each side, not one. Defining `isEqual` alone does not change `==`. Equal contents do not merge objects. Operator overloading is not writing several same-name functions with different parameter lists. Prefer ordinary `+` and `[]` syntax outside these demonstrations.

## Practice

> [!note] Not from the lecture
> These revision questions are newly written using the lecture’s ideas. Each code question starts fresh with the class shown above, unless it says otherwise.

**1. Which method changes the meaning of `==` for this class?**

> [!success]- Answer
> `__eq__`, with parameters `self` and the other object.

**2. Predict equality now that `__eq__` is present.**

```python
a = CashRegister()
b = CashRegister()
print(a == b)
```

> [!success]- Answer
> `True`. Both count and total match.

**3. Predict after only a receives an item.**

```python
a = CashRegister()
b = CashRegister()
a.addItem(2)
print(a == b)
```

> [!success]- Answer
> `False`. Their states now differ.

**4. Predict when totals match but counts differ.**

```python
a = CashRegister()
b = CashRegister()
a.addItem(5)
b.addItem(2)
b.addItem(3)
print(a == b)
```

> [!success]- Answer
> `False`. The equality method compares both attributes.

**5. Fill the special method name corresponding to `items[1]`.**

> [!success]- Answer
> `__getitem__`: the supplied index selects a position.

**6. Predict the explicit string-method call.**

```python
s = "py"
print(s.__add__("thon"))
```

> [!success]- Answer
> `python`. For strings, addition concatenates.

**7. Does a whole-valued float become an integer?**

```python
x = 4.0
print(x.is_integer())
print(type(x))
```

> [!success]- Answer
> `True`; `<class 'float'>`. No; `is_integer()` only tests its value.

**8. Write `same_registers(a, b)` using the overloaded operator.**

> [!success]- Answer
> ```python
> def same_registers(a, b):
>     return a == b
> ```
> The class’s `__eq__` now performs the state comparison.

## Next
[[41 Objects and classes teaching prep]] gives the five-lesson route; start at [[Worksheet 36 objects and classes]].
