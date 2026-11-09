---
topic: "Principles of Programming: Files"
lecture: "Files_default.mp4, 00:00:01–00:32:33"
source: "lectures/BUCI063H7/Files_default.txt (embedded subtitles); code checked against video frames"
---
# Files

**The question:** how can a program read data from a file and write results to another file?

**The answer:** open a file to obtain a file object, use its methods to read or write, and close it when finished. Reading advances a position in the file. Text needs converting to numbers when you want arithmetic.

> [!tip] The one idea
> Separate **the file object**, **the text read from it**, and **the value obtained by converting that text**. They are different objects, just as the caller's input and a function's result are different roles.

Built from [[02 Variables, assignment, input and output]], [[04 Loops]], [[06 Objects, methods and mutation]], and [[08 Dictionaries, tuples and strings]]. Lesson: [[Worksheet 28 files]]. Project teaching will draw on relevant course methods without adding file features.

**Source:** [timestamped subtitles](../../../lectures/BUCI063H7/Files_default.txt). Recording: `/home/suraj/Downloads/Files_default.mp4`. Subtitles contain recognition errors and a long opening cue; code spelling below was checked against the displayed code. Smaller examples labelled “adapted” use the same operations with simpler data.

> [!warning] File safety
> Opening an existing file in `"w"` mode discards its previous contents. Run writing examples only with disposable output files in a scratch folder. Never use your project code or your notes as the output file. No Battleships save/load feature is required.

## Part 1 — From keyboard and screen to files (00:00:01)

You already use `input()` to obtain text and `print()` to display it. A file gives the program another place to obtain data or put results. A text file contains encoded text; the lecture also distinguishes binary data such as images. We focus on text here.

A **file object** is the Python object through which you access an opened file. Its methods belong to that object, like the list methods you studied earlier.

```python
infile = open("sample.txt", "r")
line = infile.readline()
infile.close()
print(line.rstrip())
```

For a disposable `sample.txt` containing `one two\nthree\n`, this displays `one two`. This is an adapted reading example: `infile` is the file object; `line` is a string. Reading does not create a list of words automatically.

## Part 2 — Opening and the cursor (00:03:20, 00:06:26)

The lecturer describes a **cursor**: the place where the next read or write starts. Opening for reading starts at the beginning. Reading advances it; the next read continues from there.

```text
ASCII example:  A B C D E F
before read:   ^
after read(2):     ^
returned text: "AB"
```

```python
infile = open("sample.txt", "r")
first = infile.read(3)
second = infile.read(2)
infile.close()
print(first)
print(second)
```

With the same sample data, the output is `one`, then a line containing ` t` (a leading space and `t`). The second read does not start from the beginning again.

| Operation | Meaning in this lecture |
|---|---|
| `open(name, "r")` | Open an existing file for reading text; `"r"` is the default. |
| `open(name, "w")` | Open for writing text, creating it or replacing its contents. |
| `open(name, "rb")` | Open for reading binary data. |
| `open(name, "wb")` | Open for writing binary data. |

> [!note] Not from the lecture: binary-type clarification
> At 00:09:09 the spoken explanation calls a binary read a list of bytes. Python actually returns a `bytes` object from `read()` in binary mode. It does not return a Python `list`. Text-mode `read()` returns `str`.

## Part 3 — One line, its newline, and its words (00:09:42–00:15:36)

`readline()` returns the next line as a string, including its final newline if present. `\n` represents a newline; `\t` represents a tab. These are **escape sequences**, spellings for special characters inside strings (00:05:18).

At 00:11:56 the lecturer explains why `print(line)` can show an extra blank line: the stored string ends with `\n`, and `print` adds its own newline.

```python
line = "That makes Calamity of so long life:\n"
strippedline = line.rstrip()
words = strippedline.split()
print(len(line))
print(len(strippedline))
print(words)
```

Output, matching the displayed Shakespeare example:

```text
37
36
['That', 'makes', 'Calamity', 'of', 'so', 'long', 'life:']
```

| Expression | Result's type | Job |
|---|---|---|
| `infile.readline()` | `str` | Read text, possibly including a newline. |
| `line.rstrip()` | `str` | Return text with trailing whitespace removed. |
| `strippedline.split()` | `list` of strings | Separate words using whitespace. |

Neither string method changes the original string in place. This connects to [[06 Objects, methods and mutation]].

> [!note] Not from the lecture: `rstrip` precision
> The lecturer emphasises removing the newline. With no argument, `rstrip()` also removes trailing spaces and tabs. It does not remove leading whitespace. Check the intended data before stripping it.

## Part 4 — Writing, buffering and closing (00:15:36–00:18:46)

> “It hasn't necessarily been written to disk” — 00:17:50.

A **buffer** temporarily holds output before it is sent onward. Writing can buffer data, so an editor may not show new output immediately. `close()` finishes the file operation and flushes pending Python output. It also releases resources.

```python
outfile = open("lecture-output.txt", "w")
outfile.write("Hello, world\n")
outfile.close()
```

The disposable output file contains `Hello, world` followed by a newline. `write()` does not add that newline for you. The lecturer uses explicit `open` and `close`; these notes keep that approach rather than adding a different file-handling pattern.

Opening for writing can erase existing contents **before** `close()`. Do not interpret buffering as protection against overwriting.

## Part 5 — Formatted strings (00:18:46–00:24:18)

An **f-string** inserts values into text using braces inside a string prefixed with `f`. The lecturer's example:

```python
n = 42
print(f"I have spotted {n} camels")
```

Output: `I have spotted 42 camels`. Without the `f`, `{n}` would be literal text.

At 00:22:41 the lecturer adds formatting after a colon:

```python
pi = 3.14159265359
print(f"|{pi:15.2f}|")
```

Output:

```text
|           3.14|
```

The bars are an adapted addition to make the padding visible. `15` is the minimum field width; `.2f` requests fixed-point display with two decimal places. It affects the displayed text, not the value stored in `pi`.

| Piece | Meaning |
|---|---|
| `f"..."` | Build a formatted string. |
| `{pi}` | Insert the value. |
| `:` | Introduce formatting instructions. |
| `15.2f` | Use at least 15 character positions and show two decimal places. |

## Part 6 — The lecturer's total-and-average program (00:24:18–00:29:51)

The program reads one numeric value per line, writes the values in aligned columns, and writes their total and average. The code below follows the on-screen variable names and structure; source comments are omitted. Use fresh disposable input/output paths when prompted.

```python
inputFileName = input("Input file name: ")
outputFileName = input("Output file name: ")
infile = open(inputFileName, "r")
outfile = open(outputFileName, "w")
total = 0.0
count = 0
line = infile.readline()
while line != "":
    value = float(line)
    outfile.write(f"{value:15.2f}\n")
    total = total + value
    count = count + 1
    line = infile.readline()
outfile.write("        -------\n")
outfile.write(f"Total: {total:8.2f}\n")
avg = total / count
outfile.write(f"Average: {avg:6.2f}\n")
infile.close()
outfile.close()
```

For adapted input `2\n4\n6\n`, it processes three values, totals `12.0` and computes average `4.0`. The output formats both totals to two decimal places.

| Lines / group | Why they belong there |
|---|---|
| Input filenames | Choose where data comes from and where results go. |
| Two `open` calls | Obtain two different file objects. |
| `total` and `count` before the loop | They collect information across all lines. |
| First `readline` | Obtain something the loop condition can examine. |
| `while line != ""` | Continue until reading reports the end of the file. |
| `float(line)` | Convert text before doing arithmetic. |
| `write`, total and count updates | Process this one line. |
| Next `readline` inside the loop | Advance to a new line instead of repeating the old one. |
| Total and average after the loop | Summarise all processed lines. |
| `close` calls | Finish using both files. |

> [!warning] Limits of the lecture example
> It assumes at least one valid numeric line. An empty input makes `count` zero, so `total / count` raises `ZeroDivisionError`. A blank or non-numeric line makes `float(line)` fail. These are limits to notice, not reasons to silently change the lecturer's example.

## Part 7 — End of file and reading everything (00:27:06, 00:29:51–00:32:12)

`readline()` returns `""` at the end. A blank line in a file is usually `"\n"`, which is different. Check for end-of-file before stripping, or you can confuse a blank line with the end.

```python
infile = open("sample.txt", "r")
lines = infile.readlines()
infile.close()
print(lines)
```

For the sample, output is `['one two\n', 'three\n']`. `readlines()` reads all remaining lines into a list. The lecturer contrasts a tiny chessboard file with a potentially 500 MB employee-data file: loading everything may use too much memory. `readline()` plus the familiar `while` loop processes one line at a time.

> [!warning] Common slips
> Confusing file objects with text; forgetting that reads advance; treating `"\n"` as `""`; forgetting numeric conversion; assuming `write` adds a newline; forgetting to close; using `"w"` on an important file.

## Practice

These are lecture-revision questions. Their folded answers are separate from the hints-only Battleships worksheets.

1. What type does text-mode `readline()` return?
> [!success]- Answer
> A string, `str`; it does not parse words or numbers.

2. A file contains `abcdef`. What do consecutive `read(2)` calls return?
> [!success]- Answer
> `"ab"`, then `"cd"`; the cursor advances.

3. What distinguishes a blank line from end-of-file when using `readline()`?
> [!success]- Answer
> A blank line can be `"\n"`; end-of-file is `""`.

4. Predict `"  a b \n".rstrip().split()`.
> [!success]- Answer
> `['a', 'b']`; trailing whitespace is removed and `split` separates the words.

5. You opened the wrong existing filename with `"w"` but have not called `write`. Is the old content safe?
> [!success]- Answer
> No. Opening in `"w"` already truncates existing contents.

6. Predict `f"{2.5:.2f}"`. Does this change the original number?
> [!success]- Answer
> The string is `"2.50"`; formatting does not change the number.

7. Why does leaving the next `readline()` out of the lecturer's loop cause trouble?
> [!success]- Answer
> `line` keeps its previous nonempty value, so the loop keeps processing that line.

8. The input has no lines. Which expression in the lecturer's program fails, and why?
> [!success]- Answer
> `total / count`, because `count` is zero.

9. A file has millions of lines. Which demonstrated reading approach avoids creating a list of all lines?
> [!success]- Answer
> Read one line at a time with `readline()` and a loop.

## Next

Work through [[Worksheet 28 files]] one prediction at a time. Then [[29 Modules and exceptions]]. Use file operations only when an exercise actually requires files.
