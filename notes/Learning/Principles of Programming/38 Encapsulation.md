---
topic: "Principles of Programming: Encapsulation"
lecture: "Encapsulation_default.mp4"
source: "lectures/BUCI063H7/Encapsulation_default.txt; selected displayed code checked against video frames"
---
# Encapsulation

**The question:** Why should callers use methods rather than directly rewriting a register’s stored data?

**The answer:** Methods provide the intended way to use the object; a leading underscore signals that an attribute is internal.

> [!tip] The one idea
> An underscore means “do not use directly from outside”, not “Python blocks access”.

**Source:** [timestamped embedded subtitles](../../../lectures/BUCI063H7/Encapsulation_default.txt). Recording: `~/Downloads/Encapsulation_default.mp4`. Captions contain recognition errors; identifiers below follow the displayed code. Examples with smaller numbers and the practice questions are adaptations, not verbatim lecture exercises. Prepared, not yet taught.

**Lesson worksheet:** [[Worksheet 38 encapsulation]].

Use the initialised `CashRegister` from [[37 Constructors and self]] for the examples and code questions in this note.

## Part 1 — A safe outside interface (00:00:21–00:02:13)

**Encapsulation** means keeping internal details behind the object's intended operations. The lecturer compares this with a physical cash register: use its buttons rather than opening it and changing components. An **interface** is the set of operations offered to callers.

```mermaid
flowchart LR
    P[Calling program] --> M[addItem / clear / getCount / getTotal]
    M --> D[Internal count and total]
```

For example, `r.addItem(5)` changes both count and total together:

```python
r = CashRegister()
r.addItem(5)
print(r.getCount(), r.getTotal())
```

Output/error:
```text
1 5.0
```

## Part 2 — Direct edits can make the state inconsistent (00:02:13–00:03:18)

An **inconsistent state** is one where the stored values no longer agree with what the program intends them to represent. The recording's example is replacing the total without registering corresponding items.

```python
r = CashRegister()
r.addItem(5)
r._totalPrice = 999
print(r.getCount(), r.getTotal())
```

Output/error:
```text
1 999
```

Python permits the assignment, but the register now reports one item and a total unrelated to the one added price. **This example demonstrates misuse; it is not the recommended way to set a balance.** Use the constructor argument from the previous lecture when that alternative is intended.

## Part 3 — Language restrictions versus Python convention (00:03:18–00:04:48)

The lecture contrasts restricted/private members in Java and C++ with Python's more permissive approach. In Python the single underscore does not enforce private access.

| Name | Intended outside use | What Python enforces here |
|---|---|---|
| `r.addItem(5)` | Supported operation | Ordinary method call |
| `r.getTotal()` | Supported way to read total | Ordinary method call |
| `r._totalPrice` | Internal detail; avoid direct external use | Reading is still permitted |
| `r._totalPrice = 8` | Bypasses intended operations | Assignment is still permitted |

## Part 4 — What the leading underscore tells the reader (00:04:48–00:06:14)

The lecturer says “you should follow this convention” (00:05:39–00:05:46). The underscore documents the intended boundary for other programmers. It does not rename the attribute, encrypt it or make it inaccessible. The class's own methods can read its internal attributes.

```python
r = CashRegister()
r.addItem(2)
print(r.getTotal())
print(r._totalPrice)
```

Output/error:
```text
2.0
2.0
```

The two reads return the same number, but the getter is the intended external interface. The internal name could change if the class implementation changes.

> [!note] Not from the lecture — wording clarification
> Python supports encapsulation through an interface and conventions; the recording's “not really present” refers to enforced private access. These notes do not introduce double-underscore name mangling, properties or access decorators.

> [!warning] Common slips
> `_totalPrice` is not inaccessible. Reading it directly still bypasses the intended interface. A method does not automatically validate every input: this simple `addItem` has no negative-price check.

## Practice

> [!note] Not from the lecture
> These revision questions are newly written using the lecture’s ideas. Each code question starts fresh with the class shown above, unless it says otherwise.

**1. What does `_itemCount` signal?**

> [!success]- Answer
> An internal attribute that outside callers should not manipulate directly.

**2. Which is the intended read: `r.getTotal()` or `r._totalPrice`?**

> [!success]- Answer
> `r.getTotal()`: the class’s public operation.

**3. Does the underscore stop this assignment?**

```python
r = CashRegister()
r._totalPrice = 12
print(r.getTotal())
```

> [!success]- Answer
> `12`. No; Python allows it. It bypasses the intended interface.

**4. Predict the inconsistency.**

```python
r = CashRegister()
r.addItem(3)
r._totalPrice = 100
print(r.getCount(), r.getTotal())
```

> [!success]- Answer
> `1 100`. The count did not change when the total was overwritten.

**5. Does a getter reset the register?**

```python
r = CashRegister()
r.addItem(6)
x = r.getTotal()
print(x, r.getCount())
```

> [!success]- Answer
> `6.0 1`. No: the getter reads state.

**6. Fill the blank: outside code should call `r.____()` to reset both values.**

> [!success]- Answer
> `clear`; it updates count and total together.

**7. Does this simple class reject a negative price?**

```python
r = CashRegister()
r.addItem(-2)
print(r.getCount(), r.getTotal())
```

> [!success]- Answer
> `1 -2.0`. No. No validation branch is present; encapsulation alone does not invent one.

**8. Write a function `report(r)` returning the count and total without using internal names.**

> [!success]- Answer
> ```python
> def report(r):
>     return (r.getCount(), r.getTotal())
> ```
> The two getters read state without changing it.

## Next
[[39 Object memory]] separates a register’s identity from its contents.
