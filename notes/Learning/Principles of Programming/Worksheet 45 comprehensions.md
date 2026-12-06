---
topic: "Practice: functional programming and comprehensions"
lecture: "Functional programming and list comprehension expressions_default.mp4"
---
# Worksheet 45 — comprehensions

> [!question] Pinned problem
> Explain how this lecture transforms the tuple into a new list. Predict each result before running it. Unknown cells stay `?`; no learner answers or mastery are recorded yet.

**Source method:** basic comprehension, 00:07:04–00:08:37; condition, 00:10:27–00:11:23; transformation, 00:13:01–00:13:40. Revision: [[45 Functional programming and comprehensions]].

```python
collection_a = (1, 2, 3)
list_a = [x for x in collection_a]
list_b = [x for x in collection_a if x >= 2]
list_d = [x ** 2 for x in collection_a]
```

## First check — explain before calculating

What supplies an input, what chooses whether to keep it, and what gives its output value?

**Your answer:** ?

## Trace by hand

| Input x | Copy into list_a | x >= 2? | Included in list_b? | x ** 2 for list_d |
|---|---|---|---|---|
| 1 | ? | ? | ? | ? |
| 2 | ? | ? | ? | ? |
| 3 | ? | ? | ? | ? |

| Name | Final value | Collection type |
|---|---|---|
| collection_a | ? | ? |
| list_a | ? | ? |
| list_b | ? | ? |
| list_d | ? | ? |

## Extend only after the first trace

**Source method:** nested iteration, 00:11:23–00:13:01.

```python
collection_b = ['a', 'b', 'c']
list_c = [(x, y) for x in collection_a for y in collection_b]
```

| Stop | Your prediction |
|---|---|
| All tuples with x = 1 | ? |
| All tuples with x = 2 | ? |
| All tuples with x = 3 | ? |
| Number of tuples | ? |

**Source method:** input conversion, 00:14:55–00:16:49. Input is `1 3 5 2 6`.

| Stage in `[int(x) for x in input().split()]` | Value and type |
|---|---|
| input() | ? |
| .split() | ? |
| First int(x) | ? |
| Completed nums | ? |

**Source method:** predicate function, 00:17:22–00:19:10. Using the lecture's `is_even`, write the comprehension that keeps even values from `lista = [1, 2, 3, 4]`.

**Your work:** ?

## Check after trying

Use the reveal answers in the revision note only after your prediction. The tutor asks one question at a time and restates the current expression and rows in chat. Start here only if you choose this topic; this preparation does not replace the existing next-session priorities.
