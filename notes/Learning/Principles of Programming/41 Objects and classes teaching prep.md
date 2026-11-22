---
topic: "Teaching plan: objects and classes"
lecture: "Objects and classes; Constructors and self; Encapsulation; Object memory; Overloading"
---
# Objects and classes — five lessons

**The question:** how do we move from using lists and functions to writing our own objects?

**The answer:** start with one register's state, then introduce its blueprint, initialisation, intended interface, references and equality in that order.

> [!tip] The one idea
> Always ask “which register?” before tracing a method. Keep a box for each object and arrows from names.

Prepared from the five new recordings (about 52½ minutes), not taught. Numbering 36–40 is the local note order, not a claim about official course-topic numbers. The recordings continue each other in the order below.

| Lesson | Revision note | Worksheet | Status |
|---|---|---|---|
| 1 | [[36 Objects and classes]] | [[Worksheet 36 objects and classes]] | Prepared, not taught |
| 2 | [[37 Constructors and self]] | [[Worksheet 37 constructors and self]] | Prepared, not taught |
| 3 | [[38 Encapsulation]] | [[Worksheet 38 encapsulation]] | Prepared, not taught |
| 4 | [[39 Object memory]] | [[Worksheet 39 object memory]] | Prepared, not taught |
| 5 | [[40 Overloading]] | [[Worksheet 40 overloading]] | Prepared, not taught |

## Lesson 1 — Two items, one register

**Source:** Objects and classes, 00:01:10–00:15:37.

1. Begin with the pinned worksheet code, not OOP terminology. Ask for the state after adding price 4. Wait.
2. Add price 6. Separate “two items” from “ten pounds”. Ask which value the getter returns and where the caller stores it.
3. Draw a second register with price 3. Ask whether the first register changes. Only then name object, instance and class.
4. Read the four method bodies: distinguish state changes from return values.
5. Preserve the first lecture's missing-initialisation bug: ask what happens if `clear()` is omitted. Do not pretend it is already a finished class.

**Move on when:** the learner can trace a fresh pair of prices and explain why the second register is independent. If not, use two boxes with count/total columns.

## Lesson 2 — Initial state and “which object?”

**Source:** Constructors and self, 00:00:06–00:15:57.

1. Show the missing attribute from lesson 1. Add `__init__`, then ask for a fresh register's count before any `addItem` call.
2. Trace `b.addItem(7)` with `self = b` and `price = 7`. Do not pass `self` explicitly at the call site.
3. Trace `a.copy(b)` in two rows: read b, write a. Add another item to b and ask whether a changes.
4. Compare local assignment with `self._itemCount`. Keep separate boxes for local names and stored attributes.
5. Show the alternative initial-balance constructor, not two same-name initialisers at once.
6. Check the slide's current-total guard with current total 100 and price 5. Ask whether it really caps the resulting total. The answer follows `<=`, not the ambiguous subtitle wording.

**Move on when:** a fresh `x.copy(y)` trace correctly identifies receiver, source and destination without a hint. This revisits the learner's earlier caller/parameter/return difficulty; do not infer mastery from old passing project checks.

## Lesson 3 — Use the buttons, not the internal wires

**Source:** Encapsulation, 00:00:21–00:06:14.

1. Trace the public `addItem(5)` call and getter first.
2. Predict the direct `_totalPrice = 999` assignment. Ask separately whether Python permits it and whether it respects the class's intended use.
3. Explain the underscore convention after the contrast. It is not enforced private access.
4. Ask for a report function using getters. Ask whether negative-price validation exists in this particular method body; do not add it unasked.

**Move on when:** the learner distinguishes “allowed by Python” from “intended interface” and can explain the inconsistency in their own words.

## Lesson 4 — Same contents versus same object

**Source:** Object memory, 00:00:09–00:05:25.

1. Draw the two fresh registers before comparing them. Ask how many boxes there are.
2. Give both the same state. Predict default `==` before showing its result.
3. Add `isEqual`, then trace the two comparisons joined by `and`.
4. Add a zero-priced item to only one register. Ask which comparison now fails.
5. Connect to the earlier aliasing lesson with `b = a`; label that connection as additional practice, not a new claim about the recording.

**Move on when:** equal totals with different counts and two names for one object are both explained on fresh cases. If confused, draw arrows rather than repeat “reference”.

## Lesson 5 — Put the meaning behind the familiar symbol

**Source:** Overloading, 00:00:00–00:09:15.

1. Replace `isEqual` with the displayed `__eq__(self, y)` and predict all three comparisons in the worksheet.
2. Confirm that changing equality does not combine the two objects.
3. Relate `[]` to `__getitem__` and `+` to `__add__` using the familiar list/string examples. Prefer ordinary syntax outside this explanation.
4. Explain the string-conversion slide correction: `str` uses `__str__` directly, not the table's `__repr__` label.
5. Test `is_integer()` on 3.0 and 3.5. Ask whether the type changes. Connect this to the simplified earlier memory diagrams without teaching a new memory model all at once.

**Move on when:** the learner can predict equal totals/different counts under the overloaded method and explain which method implements the syntax.

## Delivery and acceptance

- One prediction and one reasoning step per message. Repeat the current state in chat; the learner should not need to scroll.
- Detailed answers stay in revision notes. Leave worksheet answer cells as `?` until the learner attempts them.
- No new learner `main.py` files were created. If VS Code practice is later requested, create only the task and checks and leave implementation to the learner.
- Record demonstrated performance separately from preparation. No learning-status upgrade is justified by notes being written or examples passing.

## Source review and limitations

Embedded subtitles were extracted for all five recordings; selected displayed code was checked with labelled frames in `lectures/BUCI063H7/oop-review/`. This was transcript review plus sampled visuals, not continuous audiovisual playback. Adapted examples and all short writing answers were executed locally. No Codio run or learner assessment occurred. An independent reviewer launch failed because its configured model was not available; no substitute reviewer ran.
