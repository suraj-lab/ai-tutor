---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, Seat allocation (dictionaries)
lecture: "Dictionaries, tuples and strings (08), Loops (04), Lists and sets (07). `join` was covered in the live lecture."
---
# Codio: Seat allocation

**The problem:** an operator types lines in the format `{PASSENGER-NAME} {SEAT}`. The seat is what follows the **last space**, and everything before it is the passenger's name (names can have several words). If a passenger's seat is entered again, their seat is **updated**. After the operator types `END`, print the passengers with their seats.

| Input | Output |
|---|---|
| `Richard Brownlow 54A` | `Richard Brownlow 66C` |
| `Fred Bloggs 31B` | `Fred Bloggs 31B` |
| `Richard Brownlow 66C` | |
| `END` | |

**The answer in one line:** read lines in a `while` loop until `END`, store each passenger in a **dictionary** keyed by name (a repeat replaces the old entry), then print the stored lines.

> [!tip] The one idea
> Ask of the stored data: **"if the same name comes again, should it be added again or replace the old one?"**
> - **Add again** (keep repeats) → a **list** and `append` (as in [[12 Codio - Sort some sums]]).
> - **Replace** → a **dictionary**, `d[key] = value`. The same line adds a new key or updates an existing one.

*Built from [[08 Dictionaries, tuples and strings]], [[04 Loops]] and [[07 Lists and sets]]. All code was run in Python.*

---

## Part 1 — Do the example by hand first

| Line typed | Name (everything before the last space) | Seat (after the last space) |
|---|---|---|
| `Richard Brownlow 54A` | `Richard Brownlow` | `54A` |
| `Fred Bloggs 31B` | `Fred Bloggs` | `31B` |
| `Richard Brownlow 66C` | `Richard Brownlow` | `66C` |

The third line has the **same name** as the first, so Richard's seat changes from `54A` to `66C`. In the output Richard is still listed **first**.

---

## Part 2 — The plan

| Step                      | What you need                                                                                 | Where it comes from                                          |
| ------------------------- | --------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| 1. Read lines until `END` | a `while` loop: read first, test, read the **next** line as the last line of the body         | words-until-`stop` example, [[04 Loops]] (00:10:03–00:16:01) |
| 2. Split a line           | `passenger.split()` gives a list of words                                                     | [[08 Dictionaries, tuples and strings]] (00:31:05–00:31:55)  |
| 3. The seat               | the **last** item, `words[-1]`                                                                | negative indexes, [[07 Lists and sets]] (00:05:36)           |
| 4. The name               | everything **except** the last item, `words[:-1]`, glued into one string with `" ".join(...)` | slicing (00:11:54–00:14:38); `join` from the live lecture    |
| 5. Store the pair         | a **dictionary**, created once **before** the loop                                            | [[08 Dictionaries, tuples and strings]] (00:06:54–00:08:03)  |
| 6. Print                  | the stored lines                                                                              | Part 3 or Part 4                                             |

---

## Part 3 — Your solution (no `for` loop)

```python
passenger = input()

d = dict()

while passenger != "END":
  words = passenger.split()
  name = " ".join(words[:-1])
  d[name] = passenger
  passenger = input()

print("\n".join(d.values()))
```

(The `seat = words[-1]` line from earlier isn't needed here, because the **whole line** is stored.)

### Line by line

| Line | What it does | Why |
|---|---|---|
| `passenger = input()` | read the first line into `passenger` | the loop test needs a value to look at |
| `d = dict()` | an empty dictionary, **before** the loop | created once. `d = {}` means the same ([[08 Dictionaries, tuples and strings]], 00:03:37) |
| `while passenger != "END":` | keep going until the line is exactly `END` | you don't know how many lines there will be. `"END"` is in **quotes** (it's text, not a variable) |
| `words = passenger.split()` | `['Richard', 'Brownlow', '54A']` | the line cut at the spaces |
| `name = " ".join(words[:-1])` | `'Richard Brownlow'` | drop the seat, glue the rest back with spaces |
| `d[name] = passenger` | key is the name, value is the **whole line** | a repeated name **replaces** the old line |
| `passenger = input()` | read the **next** line | last line of the body, so the loop can finish. It must be **assigned** to `passenger` |
| `print("\n".join(d.values()))` | print the stored lines, one per line | after the loop, not indented |

### How the dictionary changes

| After line | `d` |
|---|---|
| `Richard Brownlow 54A` | `{'Richard Brownlow': 'Richard Brownlow 54A'}` |
| `Fred Bloggs 31B` | `{'Richard Brownlow': 'Richard Brownlow 54A', 'Fred Bloggs': 'Fred Bloggs 31B'}` |
| `Richard Brownlow 66C` | `{'Richard Brownlow': 'Richard Brownlow 66C', 'Fred Bloggs': 'Fred Bloggs 31B'}` |

Richard's **value** was replaced, and his **position** stayed first. That's why the output order matches the problem.

> [!note] Dictionary order
> The dictionaries lecture says order is significant "since version 3.6" (00:03:18). The official guarantee is from 3.7. Printing in this order relies on it.

### What `join` does with `d.values()`
`"\n".join(...)` glues a list of **strings** into one string, with `\n` (a new-line character, backslash not forward slash) **between** the pieces. `print` then shows it as separate lines. `d.values()` gives only the values, which here are the full lines.

| Call | Gives (for the example) |
|---|---|
| `list(d)` (the keys) | `['Richard Brownlow', 'Fred Bloggs']` |
| `d.values()` | `['Richard Brownlow 66C', 'Fred Bloggs 31B']` |
| `d.items()` (the pairs) | `[('Richard Brownlow', 'Richard Brownlow 66C'), ('Fred Bloggs', 'Fred Bloggs 31B')]` |

> [!note] Source
> `join` and `.values()` are not in the recorded lectures I have transcripts for. They come from the live lecture and from running them in Python. The recorded dictionaries lecture shows `for key in d` and `.items()`.

---

## Part 4 — The version from the recorded lectures (with a `for` loop)

```python
passenger = input()

d = {}

while passenger != "END":
  words = passenger.split()
  seat = words[-1]
  name = " ".join(words[:-1])
  d[name] = seat                  # the value is just the seat
  passenger = input()

for name in d:                    # name is each KEY
  print(name, d[name])            # look up the seat; print adds the space
```

or the `items()` loop (dictionaries lecture, 00:11:04–00:12:02):

```python
for name, seat in d.items():
  print(name, seat)
```

### The two versions compared

| | Part 3 (`join`) | Part 4 (`for`) |
|---|---|---|
| Value stored | the whole line | just the seat |
| Printing | one `print` | a `for` loop |
| Example output | `Richard Brownlow 66C` / `Fred Bloggs 31B` | same |
| Only `END` typed | prints **one empty line** | prints nothing |

> [!warning] A small difference
> With no passengers (just `END`), `"\n".join(d.values())` joins an empty list into `''`, and `print('')` prints **one empty line**. The `for` version prints nothing at all. If Codio compares output exactly, this could matter. I haven't seen its tests.

---

## Part 5 — The mistakes we hit on the way (all reproduced)

| # | What was written | What happened | The fix |
|---|---|---|---|
| 1 | `while passenger != END:` | `NameError: name 'END' is not defined`. `END` without quotes is a **variable name**. | `"END"` in quotes, like `"stop"` in the lecture |
| 2 | `d = dict{}` | `SyntaxError: invalid syntax`. Two spellings mixed. | `d = {}` (lecture) or `d = dict()` |
| 3 | `passenger.split(-1)` | `TypeError: must be str or None, not int`. Inside `split(...)` goes the **separator**. | `-1` is an **index**: `passenger.split()[-1]` or `words[-1]` |
| 4 | `input()` as the last line of the body | `EOFError: EOF when reading a line`. The line was read and thrown away, so `passenger` never changed. | `passenger = input()` |
| 5 | `name` worked out **above** the loop | the dictionary held only the first passenger: `{'Richard Brownlow': 'Richard Brownlow 54A'}` | put it **inside** the loop body |
| 6 | a **list** with `append(name + " " + seat)` | Richard appears **twice** (`54A` and `66C`): `append` always adds | a dictionary: `d[name] = ...` replaces |
| 7 | `d.append(...)` | `AttributeError: 'dict' object has no attribute 'append'`. `append` is a list method. | `d[key] = value` |
| 8 | `d[name] = seat` with `print("\n".join(d.values()))` | only the seats: `66C` / `31B`. `values()` leaves out the keys. | store the whole line (`d[name] = passenger`), or print with a loop over `d` |
| 9 | output `66` / `31B` | most likely the third input line was `Richard Brownlow 66` (no `C`): I reproduced exactly that output with the correct code, but it was never confirmed. | when the output looks odd, check the input you typed before changing the code |

### Why `"END"` needs quotes
Quotes make text (a **string literal**). Without them Python looks for a **variable** called `END` ([[01 Simple data types]], 00:04:54; [[02 Variables, assignment, input and output]]).

### `( )` or `[ ]`?

| Symbol | Goes with | What it holds | Example |
|---|---|---|---|
| `( )` after a method | `split(...)` | the **argument** (here the separator) | `split(",")` |
| `[ ]` after a list | `words[-1]` | the **index** (which item) | `words[-1]`, `words[:-1]` |
| `[ ]` after a dictionary | `d[name]` | the **key** | `d["Richard Brownlow"]` |

---

## Part 6 — Tested

I ran all three versions (Part 3, the `for` loop, the `items()` loop):

| Input | Output |
|---|---|
| the problem's example | `Richard Brownlow 66C` / `Fred Bloggs 31B` |
| `Madonna 1A` (one-word name) | `Madonna 1A` |
| `Mary Ann Van Der Berg 12C` | `Mary Ann Van Der Berg 12C` |
| `Ann Lee 1A`, `Bob Ray 2B`, `Ann Lee 3C`, `Ann Lee 4D` | `Ann Lee 4D` / `Bob Ray 2B` (Ann stays first) |
| `A B 1A`, `C D 2B`, `E F 3C`, `A B 9Z` | `A B 9Z` / `C D 2B` / `E F 3C` |
| only `END` | `join`: one empty line. `for`: nothing |

---

> [!warning] Common slips
> - `END` without quotes.
> - A bare `input()` at the end of the loop, instead of `passenger = input()`.
> - Creating `d` **inside** the loop (it's reset every pass, so only the last passenger survives).
> - Using a list when a repeat should **replace**.
> - Expecting `d.values()` to include the names.
> - `d.append(...)`: dictionaries don't have `append`.
> - Writing `\n` as `/n`.
> - Typing the test input wrongly and blaming the code (a likely cause of the `66` output).

---

## Weak points from this problem (for next time)

What went well first: you spotted that the dictionary must be created before the loop, you wrote `d[name] = seat` correctly, you got the `while` pattern right once the quotes were fixed, you questioned whether a `for` loop was really needed (and were right that it wasn't), and your final program was correct and tidy.

What to practise:

| # | Weak point | What to remember |
|---|---|---|
| 1 | **Quotes on text**: `END` vs `"END"` | text in a comparison needs quotes. No quotes means a variable |
| 2 | **Brackets**: `split(-1)` vs `words[-1]`, and `dict{}` | `( )` holds arguments, `[ ]` holds an index or key, `{ }` makes a dict or set |
| 3 | **Storing a read value**: bare `input()` | to keep it, assign it: `passenger = input()` |
| 4 | **Choosing list or dictionary** | ask: does a repeat **add** or **replace**? |
| 5 | **What dictionary methods return** | `values()` is values only. `items()` is the pairs. The keys come from looping over `d` |
| 6 | **Things that belong inside the loop** | anything worked out from the current line goes **in** the body; things created once go **before** it |
| 7 | **Checking your own input** (a guess, not confirmed) | a short test line (`66` instead of `66C`) reproduces the odd output, so check the input first |

---

## Practice

**1.** Why does `while passenger != END:` give a `NameError`, and what's the fix?
> [!success]- Answer
> Without quotes, `END` is read as a **variable name**, and none exists: `NameError: name 'END' is not defined`. Write `"END"`, which is a string.

**2.** Write an empty dictionary and an empty set.
> [!success]- Answer
> Dictionary: `{}` (or `dict()`). Set: `set()`, because `{}` already means an empty dictionary.

**3.** For `words = "Mary Ann Van Der Berg 12C".split()`, what are `words[-1]`, `words[:-1]` and `" ".join(words[:-1])`?
> [!success]- Answer
> `'12C'`, then `['Mary', 'Ann', 'Van', 'Der', 'Berg']`, then `'Mary Ann Van Der Berg'`. `[-1]` is the last **item**, `[:-1]` is a **list** of everything before it, and `join` turns that list into one string.

**4.** What's wrong with `passenger.split(-1)`, and what did you mean?
> [!success]- Answer
> The brackets after `split` take a **separator string**, so a number gives `TypeError`. `-1` is an index, which goes in square brackets on a list: `passenger.split()[-1]`.

**5.** If you used a list and `result.append(name + " " + seat)` for the example, what is in the list at the end?
> [!success]- Answer
> `['Richard Brownlow 54A', 'Fred Bloggs 31B', 'Richard Brownlow 66C']`. `append` always adds, so Richard is there twice. The problem wants his seat **updated**, so use a dictionary.

**6.** After the three example lines with `d[name] = passenger`, what is `d`, and which name is first?
> [!success]- Answer
> `{'Richard Brownlow': 'Richard Brownlow 66C', 'Fred Bloggs': 'Fred Bloggs 31B'}`. Richard is first: assigning to an existing key replaces the value but keeps the key's position.

**7.** Predict the output for `Ann Lee 1A`, `Bob Ray 2B`, `Ann Lee 3C`, `Ann Lee 4D`, `END`.
> [!success]- Answer
> `Ann Lee 4D` then `Bob Ray 2B`. Ann was added first, her entry is replaced twice (still first), and the last value wins.

**8.** With `d[name] = seat` (just the seat), what does `print("\n".join(d.values()))` print for the example, and why?
> [!success]- Answer
> `66C` and `31B` on separate lines. `d.values()` gives only the values (the seats). The names are the **keys**, and `values()` leaves them out.

**9.** What happens if the last line of the loop body is `input()` instead of `passenger = input()`?
> [!success]- Answer
> The line is read and discarded, so `passenger` never changes and the loop test never becomes false. It keeps reading until the input runs out (`EOFError` when I ran it with fixed input).

**10.** What's the difference between `( )` after `split`, `[ ]` after a list, and `[ ]` after a dictionary?
> [!success]- Answer
> `split(...)` takes an **argument** (the separator). `words[-1]` takes an **index** (a position). `d[name]` takes a **key** (and gives its value).

**11.** Write the last two lines of the program so it prints `name seat` using a `for` loop, if the dictionary stores `d[name] = seat`.
> [!success]- Answer
> ```python
> for name in d:
>   print(name, d[name])
> ```
> or `for name, seat in d.items():` with `print(name, seat)`.

**12.** What does each version print when only `END` is typed?
> [!success]- Answer
> The `join` version prints **one empty line** (`"\n".join([])` is `''` and `print` adds a new line). The `for` version prints nothing.

**13.** Where must `d = dict()` go, and what happens if it's inside the loop?
> [!success]- Answer
> Before the loop, so it's created once. Inside the loop it's reset on every pass, so only the **last** passenger survives (for the example: just Richard).

---

## Next
- Back to [[Principles of Programming/00 Progress]].
