---
topic: Principles of Programming (BUCI063H7), Topic 3 Codio problem, Neighbours of same sign (adjacent pairs, Boolean precedence, flags)
lecture: "Lists and sets (07), Programming with conditions (03), Loops (04)"
---
# Codio: Neighbours of same sign

> [!question] The question
> Given a sequence of numbers, find and print the first adjacent elements which have the same sign. If there is no such pair, print NONE.
>
> Example — Input `-1 2 -3 -4 -5 1 2`, Output `-3 -4`.

**The problem:** given a sequence of numbers, find and print the **first** adjacent pair with the same sign. If there is no such pair, print `NONE`.

| Input | Output |
|---|---|
| `-1 2 -3 -4 -5 1 2` | `-3 -4` |

**The answer in one line:** walk the list comparing each element with the one after it, stop printing after the first match, and use a **flag** to remember whether a match was ever found (no `break` allowed).

**Runnable file:** `~/Projects/ai-tutor/codio-solutions/15_neighbours_same_sign.py`

> [!tip] The one idea
> "Adjacent pair" means `nums[i]` and `nums[i+1]` — **one index apart**. That single fact forces two design decisions: the loop must stop **one short** of the end (there is no `i+1` at the last index), and the pair is compared **numerically**, so `int()` comes before `<` or `>`.

*Built from [[07 Lists and sets]] and [[03 Conditions]]. All code run in Python.*

---

## Part 1 — The pair, and where the loop must stop

`nums = ['-1','2','-3','-4','-5','1','2']` has 7 elements, indexes 0–6.

| i | pair | same sign? |
|---|---|---|
| 0 | `-1, 2` | no |
| 1 | `2, -3` | no |
| 2 | `-3, -4` | **yes** ← first |
| 3 | `-4, -5` | yes |
| 4 | `-5, 1` | no |
| 5 | `1, 2` | yes |

The last usable `i` is **5**, not 6, because `i+1` would be 7 and there is no element 7. So `range(len(nums) - 1)`.

> [!warning] The classic crash
> With `range(len(nums))`, the final pass asks for `nums[7]`: `IndexError: list index out of range`. The `- 1` is not decoration.

---

## Part 2 — What "same sign" actually means

Two numbers share a sign when they are **both negative** or **both positive**:

```python
(int(a) > 0 and int(b) > 0) or (int(a) < 0 and int(b) < 0)
```

Two things to notice:

1. It is four comparisons, not two. "Both negative" alone misses `1 2` in the example — that pair is also adjacent and also same-sign.
2. `int()` comes **first**. `nums[i]` is the string `'-3'`, and comparing a string to `0` is not the same question (`'-3' < 0` raises `TypeError`).

There is a shorter version: `int(a) * int(b) > 0`. Same answer (`+×+=+`, `−×−=+`, mixed gives `−`), but it hides the reasoning inside multiplication. Shorter is not always better.

---

## Part 3 — Stopping after the first pair without `break`

The constraint for this problem: no `break`. So the loop runs to the end regardless, and a **flag** does the remembering:

```python
found = False

for i in range(len(nums) - 1):
    if not found and ((int(nums[i]) > 0 and int(nums[i+1]) > 0) or (int(nums[i]) < 0 and int(nums[i+1]) < 0)):
        print(nums[i], nums[i+1])
        found = True

if not found:
    print("NONE")
```

### Why `not found and` is needed
Without it the loop prints **every** same-sign pair. Trace with the guard in place:

| i | pair | `found` | `not found` | prints? |
|---|---|---|---|---|
| 0 | -1, 2 | False | True | no (different signs) |
| 1 | 2, -3 | False | True | no |
| 2 | -3, -4 | False | True | **yes**, then `found = True` |
| 3 | -4, -5 | True | False | no — `False and …` short-circuits |
| 4 | -5, 1 | True | False | no |
| 5 | 1, 2 | True | False | no |

After the first match, `not found` is `False`, and `False and anything` is immediately `False`, so the sign test is never even evaluated.

> [!note] This is the replacement for `break`
> `break` stops the loop. The flag keeps the loop going but stops it **acting**. `for...else` is the third option — it needs `break`, so it was off-limits here. All three express "find the first match, or say NONE".

---

## Part 4 — The bug that failed the Codio check

This is the most valuable mistake in the whole exercise.

```python
if not found and (A) or (B):
```

`and` binds **tighter** than `or`, so this parses as:

```python
(not found and A)  or  (B)
```

The guard only protects the positive half. The negative half sits outside it and ignores `found` completely.

Observed output — and it names the diagnosis:

```
Output:   -3 -4
          -4 -5
Expected: -3 -4
```

Only **negative** pairs repeat. The positive pair `1 2` was correctly suppressed. That asymmetry is the fingerprint of a precedence bug.

The fix is a second pair of brackets around the whole sign condition:

```python
if not found and ((a > 0 and b > 0) or (a < 0 and b < 0)):
```

---

## Part 5 — Tested

| Input | Output |
|---|---|
| `-1 2 -3 -4 -5 1 2` | `-3 -4` ✓ |
| `-1 2 -3 4` | `NONE` |
| `1 2 3` | `1 2` |
| `-1 2` | `NONE` |
| `5` | `NONE` (single element, loop never runs, flag stays `False`) |

---

> [!warning] Common slips
> - `range(len(nums))` instead of `range(len(nums) - 1)` → `IndexError`.
> - Comparing strings instead of `int(...)`.
> - Writing `int(nums[i] + 1)` — the `+1` must be **inside** the brackets: `nums[i+1]`.
> - Testing only "both positive" or only "both negative".
> - Forgetting the brackets around the sign test, so `not found` guards half of it.
> - Putting `print("NONE")` **inside** the loop, so it prints on every pass.
> - Setting `found = True` but never testing it.

---

## Practice

**1.** Why is the loop range `len(nums) - 1` and not `len(nums)`?
> [!success]- Answer
> Because the body uses `nums[i+1]`. At the last index there is no next element, so that pass raises `IndexError: list index out of range`.

**2.** For `nums = ['-1','2','-3','-4','-5','1','2']`, which pairs are same-sign?
> [!success]- Answer
> `-3 -4`, `-4 -5` and `1 2`. Three pairs — but the problem wants only the **first**.

**3.** Why doesn't "both negative" cover the problem?
> [!success]- Answer
> Because `1 2` is also an adjacent same-sign pair. "Same sign" = both negative **or** both positive.

**4.** Without brackets, what does `not found and A or B` mean?
> [!success]- Answer
> `(not found and A) or B` — `and` binds tighter. So `B` runs even when `found` is `True`.

**5.** The failed check printed `-3 -4` then `-4 -5` but not `1 2`. What does that tell you?
> [!success]- Answer
> The guard was applied to the positive branch only. The repeated pairs are all negative, and the positive pair was correctly suppressed — the signature of the missing bracket pair.

**6.** Why can't you just use `break`?
> [!success]- Answer
> This problem forbids it. The flag is the equivalent: keep looping, but stop acting once `found` is `True`.

**7.** What does `found = False` do if it is placed **inside** the loop?
> [!success]- Answer
> It resets every pass, so `not found` is always `True` and every same-sign pair prints. It belongs **before** the loop.

**8.** Predict the output for `-1 2 -3 4`.
> [!success]- Answer
> `NONE`. No adjacent pair shares a sign, the flag stays `False`, and `print("NONE")` runs after the loop.

**9.** What does `nums[i] + 1` do when `nums[i]` is `'-3'`, and why is it not the neighbour?
> [!success]- Answer
> It tries to add an integer to a string: `TypeError`. Even if it worked, it would change the value, not move to the next slot. The neighbour is `nums[i+1]` — the `+1` goes inside the brackets.

**10.** Write the sign test two ways: explicit comparisons, and the multiplication trick.
> [!success]- Answer
> Explicit: `(a > 0 and b > 0) or (a < 0 and b < 0)`. Multiplication: `a * b > 0`. Both need `int(...)` on the pieces first.

---

## Next
- Back to [[Principles of Programming/00 Progress]].
- The precedence lesson here reappears whenever an `and`/`or` condition is mixed — see [[03 Conditions]].
