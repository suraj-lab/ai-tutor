---
topic: Principles of Programming (BUCI063H7), Topic 4.1, Data types and memory (stack vs heap)
lecture: "Data types and memory (topic 4, lecture 1) — 15:04. Transcript: `lectures/BUCI063H7/Data types and memory_default.txt`"
---
# Data types and memory

**The question:** why does a list behave differently from an integer when you assign it, pass it to a function, or change it?

**The answer:** because Python keeps two kinds of memory. Simple values live **directly in the variable's slot on the stack**. Complex values live **on the heap**, and the variable's slot holds only a **reference** to them. Everything in [[25 Aliasing, copy and deep copy]] and [[26 Functions and memory]] follows from that one difference.

> [!tip] The one idea
> A variable is a **box on the stack** with your chosen name on the label.
> - **simple / lightweight** type (int, float, bool, string) → the **value itself** goes in the box.
> - **complex / heavyweight** type (list, dict, set) → the box holds a **note saying where the data is**, and the data lives in the heap.
>
> So `x = some_list` never copies a list. It copies a *note*.

*Lecture quotes are the lecturer's, transcribed. Every code example below was run in Python.*

---

## Part 1 — Why think about memory at all

His opening justification (00:00:29–00:01:23):

> "You might ask the question at this stage, why do we actually need to know how the Python programming language utilizes the memory? Can't we just program and let the Python interpreter worry about that?"

The answer: for simple programs you can. For anything bigger you can't, because

> "some of the most common bugs that we find in Python computer programs arise because the programmer hasn't fully understood how the more complex data types utilize the computer memory."

He names the culprit data types directly (00:01:23–00:01:52): **lists, dictionaries and sets** — and nested combinations of them.

---

## Part 2 — Stack and heap

> "The Python programming language uses the computer memory in two different ways. It uses some of the memory for what we term the stack and some of the memory for what we term the heap." (00:01:52–00:02:05)

The physical RAM is the same. What differs is **how the interpreter accesses it** (00:02:05–00:02:17).

### The metaphor (00:02:40–00:06:57)

He is explicit that this is a metaphor, not the mechanism: *"don't take this metaphor too literally… but conceptually, this is a very valid metaphor"* (00:02:26–00:02:40).

| | locker (stack) | warehouse (heap) |
|---|---|---|
| access speed | fast — just open it | slow — go in and find it |
| suits | very small items | large items |
| holds | the item itself | referenced by a **note** in the locker |

The pivot of the whole lecture (00:05:40–00:06:14): a sofa will not fit in a locker, and making lockers big enough for every possible item would be absurd. So instead **you put a note in the locker saying which warehouse, which compartment, which shelf.** That note is the reference.

---

## Part 3 — Which types go where

| | stored | examples | other names used |
|---|---|---|---|
| **simple** | value **in the stack box** | int, float, bool, string, char | "lightweight" |
| **complex** | data on the **heap**, reference in the box | list, dict, set, nested combinations | "heavyweight" |

His words (00:07:44–00:08:06):

> "those values are actually stored on the stack themselves. So we have a box on the stack with a label, with the variable name, and those values are actually stored on the stack."

and (00:08:18–00:08:44):

> "if we have a list, for instance, and we assign that list to a variable A, we'll create a box on the stack with the variable A. But rather than actually putting the list into that box, we put a reference to that list. And that reference points to the heap."

> [!note] This classification is Python-specific
> 00:08:44–00:09:27: *"the way we're classifying the different data types is specific to the Python programming language. The principles carry across into lots of other programming languages like C++ and Java, but the details might be different."* He gives the concrete case at 00:11:48–00:12:04: **in Java a string is an object and is created on the heap** — the opposite of Python.

> [!note] Not from the lecture — `id()`
> You can see sharing in code with `id()`, which gives an object's identity. Not taught in this module, so treat it as a diagnostic tool, not exam material:
> ```python
> a = [1, 2]
> b = a
> print(id(a) == id(b))   # True  — same object
> c = a[:]
> print(id(a) == id(c))   # False — different objects
> ```

---

## Part 4 — The visualiser, and the four-variable demo

Codio's visualiser is Python Tutor, and he gives the mapping that makes every screenshot readable (00:11:08–00:11:20):

| visualiser label | memory |
|---|---|
| **frames** | the stack |
| **objects** | the heap |

### The four variables (00:09:56–00:10:18, demo under Topic 4 → Demo Problems)

| variable | value | result in memory |
|---|---|---|
| `A` | a string | value **in the stack box** — nothing on the heap (00:11:20–00:11:36) |
| `B` | a list of strings | **reference** on the stack; the list and its elements on the heap (00:12:16–00:12:53) |
| `C` | an integer `20` | value **in the stack box** (00:13:17–00:13:31) |
| `D` | a dict, string → int | **reference** on the stack; the pairs on the heap (00:13:31–00:14:08) |

Two details he points out about the dictionary: the visualiser shows **no index** for it, and that is deliberate — you cannot index into a dictionary (00:14:13–00:14:26).

> [!warning] "Since Python 3.6 the order is defined"
> He says 3.6 at 00:14:31 (and the same in the dictionaries lecture). The *guarantee* in the language spec arrived in **3.7**; 3.6 was an implementation detail of CPython. Harmless in practice, but if an exam question asks for the version, the answer is 3.7.

> [!warning] An ambiguous line about strings
> At 00:12:53 the transcript reads: *"Strings are lightweight data types, so they're actually stored in the heap as part of elements 0, 1 and 2."* That reads as a contradiction after Part 3. What the demo actually shows is the **strings inside the list** appearing within the list's heap block. The simple rule from Part 3 still holds: a string assigned to a variable is stored in the stack box. Confirm against the visualiser rather than that sentence.

---

## Part 5 — Code you can run

The lecture teaches this through the visualiser; these two snippets are the same idea in text.

```python
a = "hello"      # simple: value in the stack box
b = [1, 2, 3]    # complex: reference in the box, list on the heap
print(type(a), type(b))
```
```
<class 'str'> <class 'list'>
```

Nothing in the output tells you where the data lives — and that is the point of the whole topic. **The behaviour only shows up when you copy or pass these variables**, which is why the next two lectures exist:

- assigning one variable to another → [[25 Aliasing, copy and deep copy]]
- passing a variable to a function → [[26 Functions and memory]]

---

> [!warning] Common slips
> - Thinking a list *is* the variable. The variable holds a reference; the list is elsewhere.
> - Believing "complex" means "big". It means *stored on the heap behind a reference* — a one-element list is still complex.
> - Assuming all languages work this way. Java strings are heap objects; Python strings are not.
> - Trying to `index` a dictionary. The visualiser's missing index is the hint.

---

## Practice

**1.** Which memory does a variable's *box* live in, and what does the box contain for a list?
> [!success]- Answer
> The box is on the **stack**. For a list, the box contains a **reference** to the list, which is stored on the heap.

**2.** Classify each as simple or complex: `7`, `[1, 2]`, `"abc"`, `{'a': 1}`, `3.5`, `True`.
> [!success]- Answer
> Simple: `7`, `"abc"`, `3.5`, `True`. Complex: `[1, 2]`, `{'a': 1}`. Strings are simple in Python (00:07:52–00:08:00).

**3.** In the visualiser, what do "frames" and "objects" correspond to?
> [!success]- Answer
> "frames" = the stack, "objects" = the heap (00:11:08–00:11:20).

**4.** Why is a list "complex" even when it holds a single integer?
> [!success]- Answer
> Because the classification is about **where it is stored**, not its size. A list is always created on the heap, and the variable holds a reference (00:08:18–00:08:44).

**5.** A locker holds a note rather than a sofa. What is the note, and what is the sofa?
> [!success]- Answer
> The note is the **reference** in the stack box; the sofa is the actual list/dictionary data on the **heap** (00:05:47–00:06:57).

**6.** Why does the lecturer say the stack/heap metaphor is not to be taken literally?
> [!success]- Answer
> Because the underlying mechanism is not boxing and warehouses — it is how the interpreter accesses memory. He says so at 00:02:26–00:02:40: "the actual underlying details … are slightly different. But conceptually, this is a very valid metaphor."

**7.** In Java, where does a string live, and why does that matter here?
> [!success]- Answer
> On the **heap**, because Java treats a string as an object (00:11:48–00:12:04). It matters because it shows the Python classification is a language rule, not a universal truth — so don't carry it into other modules unchecked.

**8.** At which Python version was dictionary order *guaranteed*, and what did the lecturer say?
> [!success]- Answer
> Guaranteed in **3.7**. He says "since version 3.6" — that is when CPython started doing it, not when the language required it.

**9.** What does the visualiser leave out for a dictionary, and why?
> [!success]- Answer
> No index numbers — you cannot index a dictionary; you look up by **key** (00:14:13–00:14:26).

**10.** Given `a = "hello"` and `b = [1, 2, 3]`, which variable's data is on the heap?
> [!success]- Answer
> Only `b`'s. `a`'s string is stored in its stack box. `b` holds a reference to a list on the heap.

---

## Next
- Back to [[Principles of Programming/00 Progress]].
- **[[25 Aliasing, copy and deep copy]]** — what assignment actually does to these references.
- **[[26 Functions and memory]]** — the same thing through function arguments.
- Related earlier notes: [[07 Lists and sets]] (mutability), [[06 Objects, methods and mutation]] (mutable vs non-mutating methods).
