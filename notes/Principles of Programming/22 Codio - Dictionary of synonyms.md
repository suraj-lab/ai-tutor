---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, Dictionary of synonyms (bidirectional dictionaries)
lecture: "Dictionaries, tuples and strings (08), Loops (04)"
---
# Codio: Dictionary of synonyms

> [!question] The question
> You are given a dictionary consisting of pairs of words. Every word is a synonym the other word in its pair. All the words in the dictionary are different. First line of the input specifies how many word pairs will follow. After the dictionary, there is one more word given. Find a synonym for this word.
>
> *Hint: use dictionaries.*
>
> Example — Input `3`, then `water liquid`, `fire heat`, `python java`, then `fire`. Output `heat`.

| Input | Output |
|---|---|
| `3`<br>`water liquid`<br>`fire heat`<br>`python java`<br>`fire` | `heat` |

**Runnable file:** `~/Projects/ai-tutor/codio-solutions/22_dictionary_of_synonyms.py`

> [!tip] The one idea
> "Every word is a synonym **of the other** word in its pair" means the lookup must work **both ways**. So each pair goes into the dictionary twice — `d[a] = b` and `d[b] = a`. Store only one direction and half the possible questions fail.

*Built from [[08 Dictionaries, tuples and strings]] and [[04 Loops]]. All code run in Python.*

---

## Part 1 — Reading a count first

The first line is not data, it is a **count**. So it needs `int()`, unlike everything the earlier problems read.

```python
n = int(input())
```

Compare the earlier exercises: `input()` gives a string, and `split()` gives a list of strings. Here you want one **number**, so `int()` wraps it and the value can be handed straight to `range`.

---

## Part 2 — The code

```python
n = int(input())

d = {}

for i in range(n):
    words = input().split()
    d[words[0]] = words[1]
    d[words[1]] = words[0]

word = input()

print(d[word])
```

| Line | Why |
|---|---|
| `n = int(input())` | the count, as a number |
| `d = {}` | empty dictionary, **before** the loop |
| `for i in range(n):` | exactly `n` pairs to read |
| `words = input().split()` | `'water liquid'` → `['water', 'liquid']` |
| `d[words[0]] = words[1]` | forward direction |
| `d[words[1]] = words[0]` | **reverse direction** — the line that matters |
| `word = input()` | the query, read after all pairs |
| `print(d[word])` | look the synonym up by key |

### The dictionary after the example

| key | value |
|---|---|
| `water` | `liquid` |
| `liquid` | `water` |
| `fire` | `heat` |
| `heat` | `fire` |
| `python` | `java` |
| `java` | `python` |

`d['fire']` → `'heat'`. And because both directions exist, `d['liquid']` also works.

---

## Part 3 — Tested

| input | query | output |
|---|---|---|
| the example | `fire` | `heat` ✓ |
| the example | `liquid` | `water` |
| the example | `java` | `python` |
| `1` / `big large` | `large` | `big` |

---

> [!warning] Common slips
> - Storing only `d[words[0]] = words[1]` — then querying the second word of any pair raises `KeyError`.
> - `n = input()` without `int()` — then `range(n)` fails with `TypeError: 'str' object cannot be interpreted as an integer`.
> - Reading the query **before** the loop — it would consume the first pair line.
> - Creating `d = {}` inside the loop, so only the last pair survives.
> - Using `words[1]` where you meant `words[0]`, or the reverse, in one of the two assignments.

---

## Practice

**1.** Why are there **two** assignment lines per pair?
> [!success]- Answer
> Because synonymy is mutual. The query can be either word of a pair, so both `key → value` directions must exist.

**2.** What happens with only `d[words[0]] = words[1]` if the query is `liquid`?
> [!success]- Answer
> `KeyError: 'liquid'`. Only `water` is a key; `liquid` was stored as a value.

**3.** Why does `n` need `int()` when `nums = input().split()` did not?
> [!success]- Answer
> `n` is used as a number — `range(n)` needs an integer. `split()` gives a list of strings, and `range(len(...))` only ever needed the length, which `len` already returns as an integer.

**4.** Why is the query read *after* the loop?
> [!success]- Answer
> Because the `n` pairs come first in the input. Reading the query earlier would consume a pair line and shift everything by one.

**5.** Where must `d = {}` go, and what if it is inside the loop?
> [!success]- Answer
> Before the loop. Inside, it is reset every pass, so at the end the dictionary holds only the **last** pair.

**6.** What if the query word is not in the dictionary at all?
> [!success]- Answer
> `print(d[word])` raises `KeyError` — dictionaries do not fail quietly. The problem implies the word is always present, so no guard is needed here.

---

## Next
- Back to [[Principles of Programming/00 Progress]].
- Compare the count-first `int(input())` with [[13 Codio - Seat allocation]], which read until an `END` marker instead.
