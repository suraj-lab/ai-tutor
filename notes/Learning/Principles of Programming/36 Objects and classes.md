---
topic: "Principles of Programming: Objects and classes"
lecture: "Objects and classes_default.mp4"
source: "lectures/BUCI063H7/Objects and classes_default.txt; selected displayed code checked against video frames"
---
# Objects and classes

**The question:** How do we describe several cash registers without writing each one from scratch?

**The answer:** Write one class containing the operations; create separate objects with their own changing data.

> [!tip] The one idea
> A class is the recipe. An object is one particular thing made from it.

**Source:** [timestamped embedded subtitles](../../../lectures/BUCI063H7/Objects%20and%20classes_default.txt). Recording: `~/Downloads/Objects and classes_default.mp4`. Captions contain recognition errors; identifiers below follow the displayed code. Examples with smaller numbers and the practice questions are adaptations, not verbatim lecture exercises. Prepared, not yet taught.

**Lesson worksheet:** [[Worksheet 36 objects and classes]].

Builds on [[06 Objects, methods and mutation]] and [[05 Functions]].

## Part 1 — Data and operations belong together (00:00:24–00:04:58)

The lecturer calls OOP “a very convenient methodology of writing programs and organizing the code” (00:00:33). **Object-oriented programming** means organising code around objects. An **object** has data describing its current **state**, and **methods**: operations that read or change that state.

For the cash register, the state is the number of items and their total price. Starting at `(0, 0.0)`, adding an item costing `4` changes it to `(1, 4.0)`; adding `6` changes it to `(2, 10.0)`.

| Operation | Changes this register? | Result returned by the displayed implementation |
|---|---|---|
| `addItem(price)` | Yes: count increases by 1, total by price | `None` |
| `getTotal()` | No | Current total |
| `getCount()` | No | Current count |
| `clear()` | Yes: resets count and total | `None` |

Getting a value is not the same as printing it; the caller can store the returned value in a variable.

## Part 2 — One blueprint, several instances (00:05:10–00:11:38)

The lecturer describes a class as “a recipe or a blueprint” (00:08:06). An **instance** is one particular object of that class. Two cars can have different colours while belonging to the same class; two cash registers can have different totals while offering the same methods.

```mermaid
flowchart TD
    C[CashRegister class: one blueprint] --> A[register2346: count 2, total 10.0]
    C --> B[register5375: count 1, total 3.0]
```

A capital first letter is the lecture's naming convention for user-defined classes: `CashRegister`. The variables `register2346` and `register5375` are names chosen by the program, not built-in IDs.

## Part 3 — Reading the first class definition (00:11:38–00:14:02)

This is the displayed class, without slide comments. The `class` line names the blueprint; indented `def` blocks define its methods. `self` identifies the particular register receiving the operation; [[37 Constructors and self]] explains it carefully.

```python
class CashRegister:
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
```

Runs without output.

Read `self._totalPrice = self._totalPrice + price` as: take this register's old total, add the supplied price, and store the result back on this register. `_itemCount` counts items, not pounds.

## Part 4 — Making and using separate registers (00:14:02–00:15:37)

**Important:** this first class has no initialiser. The lecturer deliberately leaves a bug to fix in the next recording. Call `clear()` first in this version so the attributes exist.

```python
register2346 = CashRegister()
register5375 = CashRegister()
register2346.clear()
register5375.clear()
register2346.addItem(4)
register2346.addItem(6)
register5375.addItem(3)
n = register2346.getCount()
print(n, register2346.getTotal())
print(register5375.getCount(), register5375.getTotal())
```

Output/error:
```text
2 10.0
1 3.0
```

Without either `clear()` or the next lecture's `__init__`, the first `addItem` reads an attribute that does not exist and raises `AttributeError`.

> [!warning] Common slips
> A class is not one particular register. `getTotal` names the method; `getTotal()` calls it. A returned value is not automatically printed. Do not use the first class without initialising its state.

## Practice

> [!note] Not from the lecture
> These revision questions are newly written using the lecture’s ideas. Each code question starts fresh with the class shown above, unless it says otherwise.

**1. Which is the blueprint: `CashRegister` or `register2346`?**

> [!success]- Answer
> `CashRegister`; `register2346` is a variable referring to one instance.

**2. Name the two pieces of state.**

> [!success]- Answer
> `_itemCount` and `_totalPrice`: number of items and their accumulated price.

**3. Predict the two values.**

```python
r = CashRegister()
r.clear()
r.addItem(8)
print(r.getCount(), r.getTotal())
```

> [!success]- Answer
> `1 8.0`. One item costs 8; count and total are different quantities.

**4. Does a getter change the count?**

```python
r = CashRegister()
r.clear()
r.addItem(2)
r.getCount()
print(r.getCount())
```

> [!success]- Answer
> `1`. Reading the count leaves it unchanged.

**5. Predict the reset.**

```python
r = CashRegister()
r.clear()
r.addItem(5)
r.clear()
print(r.getCount(), r.getTotal())
```

> [!success]- Answer
> `0 0.0`. `clear()` resets both attributes.

**6. Spot the error in this first class.**

```python
r = CashRegister()
r.addItem(2)
```

> [!success]- Answer
> `AttributeError (message wording may vary)`. The attributes have never been initialised.

**7. Fill the blank: `self._itemCount = self._itemCount + ___`.**

> [!success]- Answer
> `1`: adding one item increases the count by one, regardless of its price.

**8. Write a short function `two_items(r)` that adds prices 3 and 7, then returns the total.**

> [!success]- Answer
> ```python
> def two_items(r):
>     r.addItem(3)
>     r.addItem(7)
>     return r.getTotal()
> ```
> The caller must supply an initialised register; a freshly cleared one ends at `10.0`.

## Next
[[37 Constructors and self]] fixes the missing initialisation.
