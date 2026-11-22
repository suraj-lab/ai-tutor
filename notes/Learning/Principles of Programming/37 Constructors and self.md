---
topic: "Principles of Programming: Constructors and self"
lecture: "Constructors and self_default.mp4"
source: "lectures/BUCI063H7/Constructors and self_default.txt; selected displayed code checked against video frames"
---
# Constructors and self

**The question:** How does each new register start ready to use, and how does a method know which register to change?

**The answer:** Use `__init__` to set the initial state, and `self` to refer to the object receiving a method call.

> [!tip] The one idea
> In `a.copy(b)`, `self` is a and `other` is b: copy from b into a.

**Source:** [timestamped embedded subtitles](../../../lectures/BUCI063H7/Constructors%20and%20self_default.txt). Recording: `~/Downloads/Constructors and self_default.mp4`. Captions contain recognition errors; identifiers below follow the displayed code. Examples with smaller numbers and the practice questions are adaptations, not verbatim lecture exercises. Prepared, not yet taught.

**Lesson worksheet:** [[Worksheet 37 constructors and self]].

## Part 1 — Why the earlier program fails (00:00:06–00:02:45)

`addItem` reads the old count before storing the new count. Merely defining `clear` does not run it. The first lecture's version therefore fails unless something sets the attributes first.

```python
r = CashRegister()
r.addItem(3)
```

Output/error:
```text
AttributeError (message wording may vary)
```

## Part 2 — Initialisation happens when you create an instance (00:02:45–00:04:24)

The lecture calls `__init__` the **constructor**. Its purpose here is to give every new object sensible starting values. Write two underscores on each side of `init`. This is the earlier class with the displayed initialiser added:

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
    def copy(self, other):
        self._itemCount = other._itemCount
        self._totalPrice = other._totalPrice
```

Runs without output.

```python
r = CashRegister()
print(r.getCount(), r.getTotal())
r.addItem(3)
print(r.getCount(), r.getTotal())
```

Output/error:
```text
0 0.0
1 3.0
```

> [!note] Not from the lecture — precise Python terminology
> `__init__` initialises an already-created instance; calling it an initialiser is more precise than saying it alone allocates the object. `self` is an ordinary parameter name by convention, not a reserved keyword.

## Part 3 — A constructor can take an argument (00:04:24–00:07:54)

The slide presents this as an **alternative**, not a second initialiser to put beside the first. Replace `__init__` with the following version; keep the other methods.

```python
class CashRegister:
    def __init__(self, initial_balance):
        self._itemCount = 0
        self._totalPrice = initial_balance

r = CashRegister(20)
print(r._itemCount, r._totalPrice)
```

Output/error:
```text
0 20
```

The argument `20` is supplied by the caller; `self` is supplied automatically. This example starts with a balance but no registered items. The lecturer recommends initialising all state variables and warns not to call the constructor explicitly (00:07:28–00:07:54). For these exercises use `CashRegister(...)`, not `r.__init__(...)` to reset a register; use `clear()` to reset it.

## Part 4 — Which object receives the call? (00:07:54–00:11:55)

| Call | `self` inside the method | Explicit argument |
|---|---|---|
| `a.addItem(5)` | `a` | `price = 5` |
| `b.getTotal()` | `b` | None |
| `a.copy(b)` | `a` | `other = b` |

To call another method on the same register, use `self.getTotal()`. The slide checks the **current total**, not the item count or the proposed new total:

```python
class LimitedRegister:
    def __init__(self, total):
        self._itemCount = 0
        self._totalPrice = total

    def getTotal(self):
        return self._totalPrice

    def addItem(self, price):
        tot = self.getTotal()
        if tot <= 100:
            self._itemCount = self._itemCount + 1
            self._totalPrice = self._totalPrice + price

r = LimitedRegister(100)
r.addItem(5)
print(r.getTotal())
```

Output/error:
```text
105
```

This adapted complete example follows the slide's `<= 100`; the spoken captions fluctuate between “less than” and “does not exceed”. **It is not a hard £100 cap:** at 100 the addition is allowed and can overshoot. It does not mean “no more than 100 items”.

## Part 5 — Local names versus stored attributes (00:12:17–00:14:23)

Inside a method, `itemCount = 0` sets a local name. `self._itemCount = 0` updates the receiving object's stored state. The latter can be read by its other methods after this method returns. It is not a variable shared globally by every instance.

```python
def wrong_clear(self):
    itemCount = 0

r = CashRegister()
r.addItem(5)
wrong_clear(r)
print(r.getCount())
r.clear()
print(r.getCount())
```

Output/error:
```text
1
0
```

## Part 6 — Copy from the other register into this one (00:14:23–00:15:57)

The `copy` method in the complete class above assigns `other._itemCount` and `other._totalPrice` to `self`'s attributes. It changes an existing receiver; it does not create a third register or return one.

```python
a = CashRegister()
b = CashRegister()
b.addItem(7)
a.copy(b)
b.addItem(2)
print(a.getCount(), a.getTotal())
print(b.getCount(), b.getTotal())
```

Output/error:
```text
1 7.0
2 9.0
```

```text
a ──> register A: count 1, total 7.0
b ──> register B: count 2, total 9.0
```

The numeric state was copied; a and b still refer to separate registers. Contrast [[25 Aliasing, copy and deep copy]].

> [!warning] Common slips
> Do not pass `self` again in `r.addItem(5)`. `self` is not always the object named `r`: it is whichever object received this call. Local assignment does not reset an object's attribute. Two alternative constructors on a slide are not two definitions to paste into one class.

## Practice

> [!note] Not from the lecture
> These revision questions are newly written using the lecture’s ideas. Each code question starts fresh with the class shown above, unless it says otherwise.

**1. When does the initialiser run?**

> [!success]- Answer
> When you create an instance with `CashRegister(...)`; not when a getter is called.

**2. Fill the missing name: `def __init__(___):`.**

> [!success]- Answer
> `self`, for the no-explicit-argument version.

**3. Predict a fresh register’s state.**

```python
r = CashRegister()
print(r.getCount(), r.getTotal())
```

> [!success]- Answer
> `0 0.0`. The initialiser sets both values.

**4. In `a.copy(b)`, which register is changed?**

> [!success]- Answer
> `a`: it is `self`; `b` supplies the values.

**5. Predict the output after copying.**

```python
a = CashRegister()
b = CashRegister()
b.addItem(4)
a.copy(b)
b.clear()
print(a.getTotal(), b.getTotal())
```

> [!success]- Answer
> `4.0 0.0`. Changing b later does not change a’s copied numeric attributes.

**6. Spot the extra argument.**

```python
r = CashRegister()
r.addItem(r, 5)
```

> [!success]- Answer
> `TypeError (message wording may vary)`. Python already supplies the receiving object.

**7. Does the slide’s `tot <= 100` guarantee the new total is at most 100?**

> [!success]- Answer
> No. A current total of 100 passes; adding 5 makes 105. It checks the old total.

**8. Write `empty(self)` returning whether this register has zero items.**

> [!success]- Answer
> ```python
> def empty(self):
>     return self.getCount() == 0
> ```
> `self.getCount()` calls the getter on this register; it does not change it.

## Next
[[38 Encapsulation]] explains the leading underscore.
