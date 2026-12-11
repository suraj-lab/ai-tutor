---
topic: "Hive project — Piece, Queen and Spider constructors"
lecture: "[[37 Constructors and self]] (00:04:24 a constructor can take an argument); [[42 Inheritance]] (00:08:35 super().__init__)"
source: "Project brief: Piece class and Queen/Spider classes; hive.py skeleton"
---
# Worksheet 02 — constructors

Back to [[project-2]] · previous: [[Worksheet 01 directions]]

## The contract (from the brief)

```python
class Piece:
  x : int
  y : int
  side : bool # True for White and False for Black

  def __init__(self, in_x : int, in_y : int, in_side : bool):
    '''sets initial values'''

class Queen(Piece):
  def __init__(self, in_x : int, in_y : int, in_side : bool):
    '''sets initial values by calling the constructor of Piece'''

class Spider(Piece):
  def __init__(self, in_x : int, in_y : int, in_side : bool):
    '''sets initial values by calling the constructor of Piece'''
```

The `x : int` lines at the top of the class only **describe** the attributes ([[30 Type hints basics]]). They don't create them. The constructor has to.

## The example

```python
wq1 = Queen(-1, 0, True)
```

| After that line | Should be |
|---|---|
| `wq1.x` | `-1` ✅ |
| `wq1.y` | `0` |
| `wq1.side` | `True`, a White piece ✅ |

Needed a picture first: the arguments flow `-1 → in_x → wq1.x`, and so on.

```
wq1 = Queen(  -1  ,   0  ,  True  )
               │       │      │
             in_x    in_y   in_side
               │       │      │
          wq1.x    wq1.y   wq1.side
```

## Walkthrough: lecture 37 pattern (00:04:24)

```python
class CashRegister:
    def __init__(self, initial_balance):
        self._itemCount = 0
        self._totalPrice = initial_balance
```

- A parameter (`initial_balance`) only exists **while `__init__` runs**. To keep its value, copy it **onto `self`**.
- Arguments match parameters **by position**:

```
          Queen(        -1   ,    0   ,   True    )
                         │        │         │
def __init__(self,     in_x ,   in_y  ,  in_side ):
```

- So: `self.x = in_x` (left side = where it's stored, right side = the name holding the value). ✅ after two tries: first "initial position" (right idea, not a name), then `self.x` (the destination, not the source).

## Your code

Write the three constructors in `hive.py`. (Constructors are exempt from the required tests.)

Quick check, run in a terminal from the project folder:

```
python -c "from hive import *; q = Queen(-1, 0, True); print(q.x, q.y, q.side)"
```

Expected: `-1 0 True`

## Result ✅

- `Piece.__init__`: three `self.<name> = in_<name>` lines, written by you after the walkthrough.
- First run: `Piece` worked, `Queen` gave `AttributeError: 'Queen' object has no attribute 'x'`. Queen's own `__init__` **replaces** Piece's, which is the lecture 42 warning about forgetting `super()`.
- `Queen.__init__` and `Spider.__init__`: `super().__init__(in_x, in_y, in_side)`. It passes the same three names on, without `self`. You picked the names after the relay diagram (first guess was "Qween").
- Tutor-run check: `Queen(-1, 0, True)` → `-1 0 True`, `Spider(0, 1, False)` → `0 1 False`.

Next: [[Worksheet 03 piece_at]].


✅ Yes, `(-1,-1)` and `(1,1)`. They're the far corners, two cells away. The pattern behind it:
- In every **neighbour**, either one coordinate stays the same, or x and y change in **opposite** directions (like `-1, +1`).
- In the two corner cells, both coordinates change in the **same** direction.

The six directions are saved in Worksheet 01. **Now we start the code.** I've linked **Worksheet 02 constructors**, which covers the first thing every other function depends on.

The brief's contract:

```python
class Piece:
  def __init__(self, in_x : int, in_y : int, in_side : bool):
    '''sets initial values'''

class Queen(Piece):
  def __init__(self, in_x : int, in_y : int, in_side : bool):
    '''sets initial values by calling the constructor of Piece'''
```

Example: `wq1 = Queen(-1, 0, True)`

**Question:** After that line runs, what should `wq1.x`, `wq1.y` and `wq1.side` be?

---
---


Fair enough. That question assumed something I hadn't shown. Here it is as a picture.

`Queen(-1, 0, True)` means **"make a queen at x = -1, y = 0, on White's side"**. The constructor's job is to **store those three values inside the new piece**, so the program can ask for them later. Each value passes along like this:

```
wq1 = Queen(  -1  ,   0  ,  True  )
               │       │      │
             in_x    in_y   in_side      ← the parameter names
               │       │      │
          wq1.x    wq1.y   wq1.side      ← stored inside the piece
```

You saw this in lecture 37, where a constructor takes an argument and keeps it on `self` (00:04:24).

**Following the arrows, what value is stored in `wq1.x`?**

---
---


✅ Yes. Following the same arrows, `wq1.y` is `0`.

```
wq1 = Queen(  -1  ,   0  ,  True  )
               │       │      │
          wq1.x    wq1.y   wq1.side
```

**What is stored in `wq1.side`, and what does it mean for this piece?** (Look back at the comment in the class: `side : bool # True for White and False for Black`.)

---
---


✅ Yes. `True` means it's a White piece.

Now write that as code. Inside `__init__`, the new piece is called **`self`**, so `wq1.x` from outside is `self.x` from inside. That's the pattern from lecture 37.

**Your task:** open `hive.py` in VS Code. Replace the docstring line in `Piece.__init__` with the lines that store the three values on `self`. Keep the 2-space indentation the file already uses.

```python
  def __init__(self, in_x : int, in_y : int, in_side : bool):
    '''implement according to specification'''    ← replace this
```

Then paste your `Piece.__init__` here, or just say "done" and I'll read the file.

---
---


Here's the example from **lecture 37, Part 3 (00:04:24)**:

```python
class CashRegister:
    def __init__(self, initial_balance):
        self._itemCount = 0
        self._totalPrice = initial_balance

r = CashRegister(20)
print(r._itemCount, r._totalPrice)     # prints: 0 20
```

Line by line:

| Line | What it does |
|---|---|
| `def __init__(self, initial_balance):` | Runs **automatically** when you write `CashRegister(20)`. `self` is the new register being built, and `initial_balance` receives the `20`. |
| `self._itemCount = 0` | Stores a starting value **on the new object**: "this register has 0 items". |
| `self._totalPrice = initial_balance` | Stores the **argument** on the new object, so `r._totalPrice` is now `20`. |

The key idea: `initial_balance` only exists while `__init__` is running. Once `__init__` finishes, that name is gone, so the value only survives if you copy it **onto `self`**.

Your `Piece` works the same way, with three arguments instead of one:

```
CashRegister(20)           →  self._totalPrice = initial_balance
Queen(-1, 0, True)         →  self.x = ?
```

**Following that pattern, what goes on the right-hand side of `self.x = ?`**

---
---


That's the right idea: x holds the starting position. In code, though, the right-hand side has to be a **name that holds the value**.

Look at the `Piece` constructor's first line:

```python
def __init__(self, in_x : int, in_y : int, in_side : bool):
```

When you write `Queen(-1, 0, True)`, the `-1` gets stored in one of these parameter names, just as `20` got stored in `initial_balance`.

```
CashRegister(20)     →  20 lands in  initial_balance  →  self._totalPrice = initial_balance
Queen(-1, 0, True)   →  -1 lands in  ???              →  self.x = ???
```

**Which parameter name does `-1` land in?**

---
---


Not quite. `self.x` is the **destination**, the place we're storing the value. The question is which name the `-1` is sitting in **before** it gets stored.

Arguments are matched to parameters **by position**. The first value goes to the first name after `self`, the second value to the second name, and so on:

```
          Queen(        -1   ,    0   ,   True    )
                         │        │         │
def __init__(self,     in_x ,   in_y  ,  in_side ):
```

**Reading the arrow from `-1` straight down, which name does it land in?**

---
---


✅ Exactly. So the first line of the constructor is:

```python
self.x = in_x
```

- **Left side:** where the value is stored, which is on the piece.
- **Right side:** the name that holds the value right now, which is the parameter.

**Your turn:** open `hive.py` and replace the docstring in `Piece.__init__` with **three** lines in that pattern, one each for `x`, `y` and `side`. Indent them 2 spaces further than the `def` line.

```python
  def __init__(self, in_x : int, in_y : int, in_side : bool):
    self.x = in_x
    ???
    ???
```

Then say **"done"** and I'll read the file.

---
---


✅ Your `Piece.__init__` works. `Piece(-1, 0, True)` gives back `-1 0 True`.

I also tried a `Queen`, and it fails:

```
>>> Queen(-1, 0, True).x
AttributeError: 'Queen' object has no attribute 'x'
```

`Queen` has its **own** `__init__`, and it's still only the docstring. Python runs the Queen's version **instead of** the Piece's, so `self.x = in_x` never happens.

Your lecture 42 notes warn about exactly this:

> **Forgetting `super().__init__(...)`**: the parent's variables are never created.

The lecture's fix, from Inheritance at 00:08:35:

```python
class AcademicEmployee(Employee):
    def __init__(self, nm, prl):
        super().__init__(nm, prl)     # "call the init method of the superclass"
```

The parent (`Employee`) receives the subclass's parameters `nm` and `prl`. **For `Queen`, what would you put inside the brackets of `super().__init__( ... )`?**

---
---


Not quite. The brackets aren't for naming a class. They're for **handing over values**, just like the `-1, 0, True` you passed to `Queen(...)`.

Think of it as a relay:

```
Queen(-1, 0, True)
        │
        ▼
Queen.__init__(self, in_x, in_y, in_side)      ← -1, 0, True arrive here
        │
        │   super().__init__( ??? )             ← pass them on
        ▼
Piece.__init__(self, in_x, in_y, in_side)      ← your 3 lines store them on self
```

In the lecture example, the subclass received `nm` and `prl`, and it passed exactly those same names on: `super().__init__(nm, prl)`.

**In `Queen.__init__`, which three names are holding `-1`, `0` and `True`?**

---
---


✅ Exactly. So the line is:

```python
super().__init__(in_x, in_y, in_side)
```

You **don't** pass `self`. `super()` hands over the same object automatically, just as `self` is never written in `Queen(-1, 0, True)`.

**Your turn:** in `hive.py`, replace the docstring in **both** `Queen.__init__` and `Spider.__init__` with that line, indented 2 spaces past the `def`. Then say "done" and I'll check both.

---
---


There are two places in `hive.py`, one in each class. In VS Code, press **Ctrl+G** and type a line number to jump straight there.

**Line 44**, inside `class Queen(Piece):`

```python
42  class Queen(Piece):
43    def __init__(self, in_x : int, in_y : int, in_side : bool):
44      '''implement according to specification'''     ← replace this line
```

**Line 57**, inside `class Spider(Piece):`

```python
55  class Spider(Piece):
56    def __init__(self, in_x : int, in_y : int, in_side : bool):
57      '''implement according to specification'''     ← replace this line
```

On each of those lines, delete the `'''implement according to specification'''` text and type `super().__init__(in_x, in_y, in_side)` in its place. Keep the indentation the same, lined up under where the docstring started.

Then save and say **"done"**.

---
---
