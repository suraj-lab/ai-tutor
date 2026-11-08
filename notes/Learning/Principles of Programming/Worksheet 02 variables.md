---
topic: Principles of Programming (BUCI063H7), 02 Variables, assignment, input and output, worksheet
lecture: "~/ai-tutor/lectures/BUCI063H7/Variables_ assignments_ input and output_default_0ceedf57.txt"
---
# Worksheet: variables and assignment

Keep this note open beside the chat. Fill in the `?` cells yourself. Method: [[02 Variables, assignment, input and output]].

## The program (stays here, no scrolling)

```python
a = 5
b = a
a = a + 2
print(a, b)
```

## Step 1: predict the output
`print(a, b)` shows: `7 5` (your first answers were `7,2` and then `7,5`; `print` puts a space between values, not a comma)

## Step 2: trace it line by line
| Line        | Value of `a` after the line | Value of `b` after the line |
| ----------- | --------------------------- | --------------------------- |
| `a = 5`     | 5                           | (not set yet)               |
| `b = a`     | 5                           | 5                           |
| `a = a + 2` | 7                           | 5 (unchanged)               |

## Step 3: run it
Run the program in Python. The output is: `7 5`

> [!success]- Answer (open after Step 3)
> The output is `7 5`. `b = a` copies the value 5 into `b`. Later changes to `a` make a new value for `a` only, so `b` stays 5. Assignment gives a name a value. It doesn't link two names.

## Step 4: input is always text
```python
x = input()
print(x + 1)
```
Type `3` when asked. Predict: ?

> [!success]- Answer (open after the prediction)
> `TypeError: can only concatenate str (not "int") to str`. `input` returns the text `'3'`, and `1` is a number. Fix: `print(int(x) + 1)` prints `4`. `int` turns the text into a number.


I've made the worksheet and linked it. In Obsidian, open **Learning → Principles of Programming → Worksheet 02 variables**.

Here's the program:

```python
a = 5
b = a
a = a + 2
print(a, b)
```

Before running it, predict what `print(a, b)` shows.

---
---


Not quite. Before I say more, I want to see how you read the lines. After `b = a`, what value does `b` hold?

---
---


Yes, `b` holds 5 after `b = a`. Now line 3, `a = a + 2`. Which name does this line change: `a`, `b`, or both?

---
---


Yes, just `a`. Line 3 changes only `a`, which becomes 7. So what does `print(a, b)` show now?

---
---


The worksheet has the trace. The next part of 02 is `input`. Here's the question:

```python
x = input()
```

If you type `3`, is `x` the number 3 or the text `'3'`?

---
---


Yes. `input` always returns a string. Nothing asks the user for a type, so the text is all Python gets.

Now the next line. With `x = input()` and `3` typed, what does `print(x + 1)` do?

---
---


Not yet. The last line is `x + 1`, and the `1` has no quotes, so what is it: a string or a number?

---
---


Quotes are what make text. Which one is text: `'1'` or `1`?

---
---


Python stops with a `TypeError`. It won't add text and a number. The fix is `int(x) + 1`, which prints 4.

Which part of `int(x) + 1` turns the text into a number?

---
---


Progress is saved in the vault. We can keep going with the `+=` line from 02, which is the last part of that note.

```python
a = 5
a += 2
print(a)
```

What does this print?

---
---


Yes, 7. `a += 2` means `a = a + 2`.

That finishes the 02 check. Do you want to start 03 Conditions now, or stop here?

---
---
