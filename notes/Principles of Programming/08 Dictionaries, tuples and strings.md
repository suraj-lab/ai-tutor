---
topic: Principles of Programming (BUCI063H7), Topic 3.3, dictionaries, tuples and strings
lecture: "~/Projects/ai-tutor/lectures/BUCI063H7/Dictionaries_ tuples and strings_default_aadc7447.txt"
---
# Dictionaries, tuples and strings

**The question:** how do you store pairs, fixed sequences and text, and what can you change after creating them?
**The answer:** a **dictionary** maps keys to values and is mutable. A **tuple** is a fixed, ordered sequence and is immutable. A **string** is a sequence of characters and is immutable. Immutable objects are changed by **building a new one**.

> [!tip] The one idea
> Watch **what is mutable**, not just the container.
> - A tuple's slots can't change, but a **list inside** a tuple can.
> - Dictionary **keys** must be immutable. Dictionary **values** can be anything.
> - Strings and tuples are changed by creating a new object and reassigning the name.

*Timestamps are `hh:mm:ss`. Examples were run in Python.*

---

## Part 1 — Dictionaries (00:00:30–00:13:15)

A dictionary "stores **pairs** where there is an association between a **key** and a **value**". The classic example is the telephone book (00:00:43–00:00:56).

```python
phone_book = {"john": 12345, "marilyn": 54321}
```

- **Curly brackets**, like sets, "so we have to be careful to distinguish between the two" (00:01:21–00:01:39).
- Pairs are separated by commas. Within a pair the key and the value are separated by a **colon** (00:01:44–00:01:57).
- **Keys must be unique**: "we can only have one John Doe as a key in a particular dictionary" (00:01:57–00:02:08). So you can't have duplicate key-value pairs either (00:04:27–00:04:42).

> [!note] Not from the lecture
> Writing the same key twice in one literal doesn't error. `{"a": 1, "a": 2}` is `{'a': 2}`: the later value wins.

### What can be a key or a value (00:02:08–00:03:05)

| | Allowed | Not allowed |
|---|---|---|
| **Value** | any data type at all (00:02:13–00:02:25) | (no limit) |
| **Key** | must be **immutable**: string, integer, float, **tuple** (00:02:30–00:02:58) | lists and sets (00:02:45) |

```python
{(1, 2): "t", 3: "i", 2.5: "f"}   # fine: tuple, int and float keys
{[1, 2]: 5}                       # TypeError: unhashable type: 'list'
```
Why immutable keys: "by using that property of the keys being immutable the dictionary is very optimized for lookup" (00:05:01–00:05:15).

### Order (00:03:05–00:03:37)
The lecturer: "up until version 3.6 the order was not significant, but since version 3.6 the order is significant."

> [!warning] Not from the lecture
> Python officially guarantees insertion order from **3.7**. Don't rely on the order in graded code.

### The empty dictionary (00:03:37–00:04:27)
```python
type({})          # dict   <-- {} is a dictionary
type(set())       # set    <-- an empty set needs set() ([[07 Lists and sets]])
```
There are "similarities between a set and a dictionary", hence the shared curly brackets (00:04:14–00:04:27).

### Looking up a value (00:04:42–00:06:54)
Square brackets with the **key**:
```python
phone_book["john"]       # 12345
phone_book["david"]      # KeyError: 'david'
```
- Dictionaries are "very optimized for looking up the values based on a key". Looking up a key from a value "is not very efficient, particularly if you've got very large dictionaries" (00:04:47–00:05:36).
- A key that isn't there gives a **KeyError** and your code crashes "unless you handle that particular condition" (00:06:06–00:06:44). Handling errors ("exceptions") comes in a later topic.

> [!tip] This is the bug in the first `cross_check` attempt
> `b2[name1]` crashed with `KeyError: jim` because `"jim"` wasn't in `b2` ([[10 Codio - cross_check]]).

### Adding a pair (00:06:54–00:08:03)
```python
phone_book["david"] = 273645       # new key, new value
print(phone_book)                  # {'john': 12345, 'marilyn': 54321, 'david': 273645}
phone_book["david"]                # 273645   (now it works)
```

> [!note] Not from the lecture
> The same syntax with an **existing** key replaces its value.

### Is the key there? `in` (00:08:03–00:09:09)
```python
"marilyn" in phone_book       # True
"bob" in phone_book           # False
```
A Boolean expression "that you'll quite often see with `if` and `while`" (00:08:45–00:09:01). Use it **before** a lookup to avoid the `KeyError`:
```python
if "david" in phone_book:
    print(phone_book["david"])
```

### Deleting a pair (00:09:09–00:10:01)
```python
del phone_book["marilyn"]
```
"We only need to specify the key, remembering that the key is unique." The pair disappears.

### Looping over a dictionary (00:10:01–00:12:10)
A dictionary is an **iterable** (00:10:01–00:10:07).

**Version 1: loop over the keys** (00:10:07–00:11:04):
```python
for key in phone_book:
    print(key, phone_book[key])
```
`key` is set to the next key each pass, and you look up the value with `phone_book[key]`.

**Version 2: `items()`, two control variables** (00:11:04–00:12:02):
```python
for key, val in phone_book.items():
    print(key, val)
```
`items()` is "a method with no parameters", so it needs round brackets. Each pass `key` gets the key and `val` gets the value. "These two bits of syntax are exactly equivalent ... in Python there's more than one way to do exactly the same thing."

### Summary (00:12:10–00:13:15)
- A dictionary is **mutable**: you can change an entry.
- Its **keys** must be immutable (simple type or tuple, not list or set).
- Its **values** can be anything, mutable or immutable.
- There are many more methods, in the module resources and the Python documentation (00:12:59–00:13:15).

---

## Part 2 — Tuples (00:13:15–00:23:35)

### What a tuple is
"Very similar to lists. An ordered sequence of elements, and you can have duplicates in that sequence." (Tuples 00:13:22–00:13:31)

The key difference: "the tuple is immutable" (00:13:33–00:13:40). The number of elements is fixed when you create it.

### When to use one
(00:13:41–00:14:13) Use a tuple where:
- the number of elements is fixed and known in advance, and
- the number of elements is small.

The classic example is map coordinates, a longitude and latitude pair: `(51.5, -0.12)`.

### Why not just use a list?
(00:14:33–00:15:00) Anything you can do with a tuple, you could do with a list. But "the tuple is much more efficient". If you don't need the sequence to change, use a tuple.

### Creating and indexing
(00:15:16–00:16:50) Round brackets, comma-separated, mixed types allowed:

```python
t = (5, "is smaller than", 7)
t[1]        # 'is smaller than'
t[0:2]      # (5, 'is smaller than')
```

Indexing and slicing work exactly as for a list. A tuple is also iterable, so it works in a `for` loop (00:19:08–00:19:21):

```python
for el in (1, 2, 3):
    print(el)
```

Brackets by type: `[ ]` list, `{ }` set (and dict), `( )` tuple (00:15:25–00:15:36).

### You can't change a tuple
(00:16:54–00:17:22)

```python
t[0] = 6    # TypeError: 'tuple' object does not support item assignment
```

You also can't add an element on the end.

### Workaround: build a new tuple and reassign
(00:17:23–00:19:05) If you really need a different tuple, create a new one:

```python
t2 = (6,) + t[1:]       # (6, 'is smaller than', 7)
t = t2                  # reassign the variable name
```

"You're creating a new tuple object. You're not modifying the existing one. You're not mutating it." (00:18:56–00:19:05)

The lecture calls this "a little bit clumsy". If you do it a lot, "you should perhaps think about whether you'll be better off using a list" (00:17:52–00:18:09).

### Shorthand: leave out the brackets
(00:19:22–00:20:08)

```python
t4 = 0, 1, 2
type(t4)    # tuple
```

The round brackets are optional. Keep them if you think it's clearer.

### One-element tuple: the trailing comma
(00:20:08–00:21:11)

```python
type(("hi"))     # str    <-- just a string in brackets
type(("hi",))    # tuple  <-- the comma makes it a tuple
```

"To signify that it is a tuple we put a comma on the end, which looks a little odd, but that's the way the syntax works."

### Immutable tuple, mutable elements
(00:21:11–00:23:30) The most important tuple point in the lecture.

```python
tup = (1, 2, [10, 20])      # two ints and a list inside
```

| Attempt | Result | Why |
|---|---|---|
| `tup[0] = 6` | error | can't replace an element of the tuple |
| `tup[2] = [1]` | error | can't swap the list for another list |
| `tup[2][0] = 500` | works | changes the list *inside*; the tuple still holds the same list |
| `tup[2][1] = 600` | works | same |

After the last two lines, `tup` is `(1, 2, [500, 600])`.

"It looks as though we've mutated it, but we actually haven't, because this is the same list. But the actual element itself is mutable. Be very clear in your mind what's mutable and what's immutable." (00:23:08–00:23:30)

Two indexes in a row: `tup[2]` is the list, then `[0]` is the first element of that list.

#### Diagram

```
tup ──► ( 1 , 2 , ──► [10, 20] )
         ▲   ▲        ▲
         │   │        └── the list can change in place
         └───┴── the tuple's slots are fixed: they always point at these same objects
```

The tuple holds references. The slots can't be repointed, but the object a slot points at may be mutable.

---

## Part 3 — Strings as a collection (00:23:35–00:32:00)


(00:23:39–00:27:20) Strings are a "hybrid between a list and a tuple, but where the elements are restricted to alphanumerical symbols" (00:23:57–00:24:09).

```python
st = "abcd01"
st[0]       # 'a'
st[5]       # '1'  (the last character)
st[0:4]     # 'abcd'   (index 0 up to 4 minus 1)
```

- Indexing and slicing work as on lists and tuples.
- A string is **immutable**, "more similar to a tuple than to a list" (00:25:41–00:25:55):

```python
st[0] = "x"     # TypeError: 'str' object does not support item assignment
```

To change one character, build a new string using a slice (00:26:20–00:27:08):

```python
st2 = "x" + st[1:]      # 'xbcd01'
st                      # still 'abcd01'
```

You can also reassign the same variable: `st = "x" + st[1:]` (00:27:09–00:27:18).

### Useful string methods (00:28:36–00:31:55)
All of these return a **new** string or list, because the original is immutable.

```python
msg = "this is a test string\n"     # \n is an escape character: one new-line character
msg.upper()     # 'THIS IS A TEST STRING\n'
msg.rstrip()    # 'this is a test string'   (strips the new line at the end)
msg.split()     # ['this', 'is', 'a', 'test', 'string']
```

- `upper()`: handy when you don't know if the user typed lowercase or uppercase. Convert, then test against one form (00:30:18–00:30:44).
- `rstrip()`: strips trailing whitespace such as the new line (00:30:44–00:31:00).
- `split()`: splits on spaces and returns a **list** of words. The lecturer says you'll "need to use this quite extensively potentially" in the Codio problems (00:31:05–00:31:55).

The lecturer recommends skimming the `str` page in the Python standard library docs, so you don't write code for something a method already does (00:27:47–00:28:36).

---

## Part 4 — Mutable vs immutable (00:12:19–00:33:15)

### The reference

| Type | Mutable? | Ordered? | Index? | Duplicates? | Bracket |
|---|---|---|---|---|---|
| int, float, bool | no | n/a | n/a | n/a | n/a |
| string | no | yes | yes | yes | quotes |
| tuple | no | yes | yes | yes | `( )` |
| list | yes | yes | yes | yes | `[ ]` |
| set | yes | no | no | no | `{ }` |
| dictionary | yes | keys looked up | by key | keys unique | `{ }` |

### Rules for what goes inside what
- **Dictionary keys** must be immutable: an int, float, string or tuple. Not a list or a set. Values can be anything (Tuples 00:12:19–00:12:55).
- **Set elements** must be immutable (Sets 00:28:29–00:28:57).
- **Tuple and list elements** can be anything (Tuples 00:14:17–00:14:30; Sets 00:30:16–00:30:22).

### Reassignment vs mutation
(Tuples 00:32:00–00:33:00)

```python
x = 5
x = x + 1       # a NEW int object is created, then the name x is pointed at it
```

"We're not actually changing the object. We're creating a new object and reassigning that new object to the old variable name."

| | What happens | Examples |
|---|---|---|
| Mutation | the same object changes in place | `lst.append(1)`, `s.add(5)`, `tup[2][0] = 500` |
| Reassignment | a new object is made, the name points at it | `x = x + 1`, `st = "x" + st[1:]`, `t = (6,) + t[1:]` |

The lecturer's point: think about what's happening at the memory level, "particularly when you're distinguishing whether it's an assignment or a reassignment" (00:32:38–00:33:00).

> [!warning] Common slips
> - Thinking a tuple's contents can never change: a list *inside* a tuple still can.
> - Writing `{}` for an empty set: it's a dictionary. Use `set()`.
> - Writing `("a")` for a one-element tuple: it needs the comma, `("a",)`.
> - Putting a list or a set in a set.
> - Indexing a set (`s[0]`).
> - Assigning the result of `add` or `append`: they return `None`.


---

## Practice

### Dictionaries

**1.** With `phone_book = {"john": 12345, "marilyn": 54321}`, what are `phone_book["john"]`, `"marilyn" in phone_book` and `"bob" in phone_book`?
> [!success]- Answer
> `12345`, `True`, `False`.

**2.** What does `phone_book["david"]` do if `david` isn't a key? How do you avoid it?
> [!success]- Answer
> `KeyError: 'david'`: the code crashes. Check first: `if "david" in phone_book:` and only then look it up.

**3.** Which can be keys: `"a"`, `5`, `2.5`, `(1, 2)`, `[1, 2]`, `{1}`?
> [!success]- Answer
> `"a"`, `5`, `2.5` and `(1, 2)`. Keys must be immutable, so the list `[1, 2]` and the set `{1}` are not allowed (`unhashable type`).

**4.** What type is `{}`? How do you make an empty set?
> [!success]- Answer
> `dict`. Use `set()` for an empty set.

**5.** After `del phone_book["marilyn"]`, what is left? What did you have to give `del`?
> [!success]- Answer
> `{'john': 12345}`. Only the **key**: keys are unique, so you don't need the value.

**6.** Write a loop using `items()` that prints each pair as `john 12345`.
> [!success]- Answer
> ```python
> for key, val in phone_book.items():
>     print(key, val)
> ```

**7.** Write a function `total(book)` that returns the sum of all the values in a dictionary of names to numbers.
> [!success]- Answer
> ```python
> def total(book):
>     t = 0
>     for name, num in book.items():
>         t += num
>     return t
> ```
> `total({"a": 1, "b": 2})` gives `3`. `t` starts at `0` before the loop, as with `result = ""` in [[04 Loops]].


### Tuples, strings and mutability

**1.** With `t = (1, 2, 3)`, what happens on `t[0] = 9`? What's the error?
> [!success]- Answer
> `TypeError: 'tuple' object does not support item assignment`. Tuples are immutable.

**2.** What are the types of `(5)` and `(5,)`?
> [!success]- Answer
> `int`, then `tuple`. The trailing comma makes the tuple.

**3.** With `tup = ("a", [1, 2], "c")`, we run `tup[1].append(3)`. Does it work? What is `tup` afterwards?
> [!success]- Answer
> It works. `tup` is `("a", [1, 2, 3], "c")`. The tuple holds the same list, and the list is mutable.

**4.** With `st = "python"`, what are `st[1:4]` and `st[0].upper() + st[1:]`? Is `st` changed?
> [!success]- Answer
> `st[1:4]` is `"yth"` (index 1 up to 4 minus 1). `st[0].upper() + st[1:]` is `"Python"`. `st` is still `"python"`, since strings are immutable and these build new strings.

**5.** What is `"one two  three".split()`? (Note the two spaces.)
> [!success]- Answer
> `['one', 'two', 'three']`. `split()` with no argument treats runs of spaces as one separator.

**6.** Write `replace_first(t, new)` that returns a new tuple with the first element replaced by `new`. `replace_first((1, 2, 3), 9)` gives `(9, 2, 3)`. Does it work for `(1,)`?
> [!success]- Answer
> `return (new,) + t[1:]`. For `(1,)` it gives `(9,)`, since `t[1:]` is the empty tuple. The comma in `(new,)` is needed, or `new` is just an int and `+` fails.

**7.** What do `x` and `y` hold at the end?
```python
x = 5
y = x
x = x + 1
```
Was any object mutated?
> [!success]- Answer
> `x` is `6` and `y` is `5`. No object was mutated: `x + 1` made a new int and the name `x` was reassigned (00:32:16–00:32:38).


---

## Next
- [[09 Codio - rev]], [[10 Codio - cross_check]] and [[11 Codio - restricted_included]]: the Codio problems that use these types.
