---
topic: "Files: lesson worksheet"
lecture: "Files_default.mp4; timestamps beside each part"
---
# Worksheet 28: files

> [!question] The problem
> Track what a file operation returns and where the next read begins. Then distinguish text parsing, numeric conversion and formatting.

Revision note: [[28 Files]]. Keep this worksheet beside the chat. Fill in one `?` at a time; we will choose the next step from your explanation. The note has worked lecture examples; this worksheet leaves your predictions unanswered.

## Part 1 — Predict two reads (00:03:20, 00:08:20)

Assume a disposable `sample.txt` contains exactly `ABCD\nEF\n`.

```python
infile = open("sample.txt", "r")
first = infile.read(2)
second = infile.read(2)
line = infile.readline()
infile.close()
```

1. Predict the three returned strings, including any newline characters.

| Name | Value | Where the next read would begin |
|---|---|---|
| `first` | ? | ? |
| `second` | ? | ? |
| `line` | ? | ? |

2. Sketch the cursor before the first read and after each read. What tells you that the second call continues rather than restarts? ?

## Part 2 — From a line to useful pieces (00:12:32–00:15:36)

```python
line = "  one two \n"
strippedline = line.rstrip()
words = strippedline.split()
```

3. Write the exact values and types of `line`, `strippedline`, and `words`. Does the original string change? ?
4. A fresh line contains `"8.5\n"`. What additional operation would let you add its numeric value to a total? Why is reading alone insufficient? ?

> [!hint]- If the objects blur together
> Draw three boxes labelled “file object”, “text returned”, and “converted value”. Put one operation on each arrow between them.

## Part 3 — Writing and formatting (00:16:04–00:24:18)

5. Compare opening a filename in `"r"` and `"w"`. What is the risk if the writing filename points to an existing note? ?
6. Predict `f"|{8.5:8.2f}|"`. Count the padding separately from the displayed number. Does formatting change the number itself? ?

## Part 4 — Trace the lecturer's loop (00:25:29–00:28:40)

The input is `2\n4\n6\n`. Read the complete program in [[28 Files]] before filling this in.

7. Trace the accumulators and stopping condition.

| Moment | Current line | Total | Count |
|---|---|---|---|
| Before processing any line | ? | ? | ? |
| After processing first value | ? | ? | ? |
| After processing second value | ? | ? | ? |
| After processing third value | ? | ? | ? |
| Read at end-of-file | ? | ? | ? |

8. What changes if the input is empty? Distinguish the loop's result from what happens when the program computes the average. ?

## Battleships transfer, without a new feature

From the `ship_from_input` contract, which ideas help interpret text such as `"4 3"`? Which file operations does the required game **not** need? Your reasoning: ?

This is a transfer question, not an instruction to implement that function yet. No save/load or logging feature is being added.

## Session record

- Prediction before running: ?
- Observed output: ?
- Reason for any difference: ?
- What I can now explain without the note: ?

## Next

[[Worksheet 29 modules and exceptions]], or return to your current exercise once the relevant idea is clear.
