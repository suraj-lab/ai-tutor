---
topic: "Principles of Programming: Object memory"
lecture: "Object memory_default.mp4"
source: "lectures/BUCI063H7/Object memory_default.txt; selected displayed code checked against video frames"
---
# Object memory

**The question:** If two registers contain the same values, are they automatically equal?

**The answer:** Not for this user-defined class with no equality override. Compare their contents explicitly with `isEqual`.

> [!tip] The one idea
> Two boxes with the same contents are still two boxes.

**Source:** [timestamped embedded subtitles](../../../lectures/BUCI063H7/Object%20memory_default.txt). Recording: `~/Downloads/Object memory_default.mp4`. Captions contain recognition errors; identifiers below follow the displayed code. Examples with smaller numbers and the practice questions are adaptations, not verbatim lecture exercises. Prepared, not yet taught.

**Lesson worksheet:** [[Worksheet 39 object memory]].

Builds on [[24 Data types and memory]] and [[25 Aliasing, copy and deep copy]].

## Part 1 — Equal contents, surprising answer (00:00:09–00:01:48)

**Identity** means which particular object something is. **State** means the current values stored inside it. Use the initialised `CashRegister` from [[37 Constructors and self]], before adding any `__eq__` method:

```python
a = CashRegister()
b = CashRegister()
a.addItem(5)
b.addItem(5)
print(a.getCount(), a.getTotal())
print(b.getCount(), b.getTotal())
print(a == b)
```

Output/error:
```text
1 5.0
1 5.0
False
```

The output is `False` even though both registers hold the same count and total. That is the specific default behaviour being illustrated, not a rule that every Python `==` compares identity.

## Part 2 — Names refer to separate allocated objects (00:01:54–00:04:02)

A **reference** lets a variable refer to an object. Each `CashRegister()` call creates a new instance. Giving two instances equal state does not merge them.

```text
a ──> object A: _itemCount 1, _totalPrice 5.0
b ──> object B: _itemCount 1, _totalPrice 5.0
```

> [!note] Not from the lecture — connection to earlier aliasing
> Assignment `b = a` gives both names the same object; it does not call `CashRegister()` or copy the state. The following check uses the earlier aliasing lesson.

```python
a = CashRegister()
b = a
b.addItem(5)
print(a.getTotal(), b.getTotal())
print(a == b)
```

Output/error:
```text
5.0 5.0
True
```

```text
a ──┐
    ├──> one object: _itemCount 1, _totalPrice 5.0
b ──┘
```

No actual memory addresses need to be known to reason about either diagram.

## Part 3 — Define the content comparison explicitly (00:04:02–00:05:25)

The displayed method is named `isEqual`, not the caption's “is is equal”. Add the `isEqual` method below inside the complete initialised class from note 37, keeping `addItem`, `clear` and the getters. The small block isolates only initialisation and equality; it is not a replacement for the full class:

```python
class CashRegister:
    def __init__(self):
        self._itemCount = 0
        self._totalPrice = 0.0

    def isEqual(self, other):
        if self._itemCount == other._itemCount and self._totalPrice == other._totalPrice:
            return True
        else:
            return False
```

Runs without output.

```python
a = CashRegister()
b = CashRegister()
a.addItem(5)
b.addItem(5)
print(a.isEqual(b))
b.addItem(0)
print(a.isEqual(b))
```

Output/error:
```text
True
False
```

The comparison uses **both** attributes, joined by `and`. Adding a zero-priced item preserves the total but changes the count, so the second comparison is `False`. `a.isEqual(b)` calls the method with `self = a`, `other = b`.

| Situation | Default `a == b` before overloading | `a.isEqual(b)` |
|---|---|---|
| Separate objects; both values match | `False` | `True` |
| Separate objects; either value differs | `False` | `False` |
| Both names refer to one register | `True` | `True` |

> [!warning] Common slips
> Two calls to `CashRegister()` create two objects. `b = a` creates no new object. Matching totals alone do not satisfy the lecture's definition of equal state. Default equality here is not the behaviour of all Python classes: lists already implement value comparison.

## Practice

> [!note] Not from the lecture
> These revision questions are newly written using the lecture’s ideas. Each code question starts fresh with the class shown above, unless it says otherwise.

**1. What does a variable such as `a` refer to?**

> [!success]- Answer
> A particular register object, not a fresh copy of its state on every use.

**2. Predict default equality of separate fresh registers.**

```python
a = CashRegister()
b = CashRegister()
print(a == b)
```

> [!success]- Answer
> `False`. No equality override exists yet, and they are distinct objects.

**3. Predict the explicit state comparison.**

```python
a = CashRegister()
b = CashRegister()
print(a.isEqual(b))
```

> [!success]- Answer
> `True`. Both start with count zero and total zero.

**4. Does equal total suffice?**

```python
a = CashRegister()
b = CashRegister()
a.addItem(5)
b.addItem(2)
b.addItem(3)
print(a.isEqual(b))
```

> [!success]- Answer
> `False`. No: the counts differ.

**5. Predict the alias case.**

```python
a = CashRegister()
b = a
b.addItem(4)
print(a.getCount(), a.getTotal())
```

> [!success]- Answer
> `1 4.0`. Both names refer to the same register.

**6. Fill the blank between the two attribute comparisons in `isEqual`.**

> [!success]- Answer
> `and`: both the count and the total must match.

**7. Will calling `a.isEqual(b)` change a’s count?**

> [!success]- Answer
> No. The method only reads both objects’ attributes.

**8. Write `same_total(a, b)` using only getters. Does this replace `isEqual`?**

> [!success]- Answer
> ```python
> def same_total(a, b):
>     return a.getTotal() == b.getTotal()
> ```
> No: it ignores the count. Registers with one item costing 5 and two costing 2 and 3 demonstrate the difference.

## Next
[[40 Overloading]] makes `==` use the chosen content comparison.
