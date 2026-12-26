---
topic: Past papers analysis — BUCI091H7 (Jan 2024, Jan 2025, Jan 2026, Apr 2026, sample)
lecture: "past papers in ~/Documents/BBK_BUCI091H7_*.pdf; AFoDSSampleExam.pdf"
---
# Past papers: what actually comes up

**The question:** which question types does the real exam set, and how many marks does each carry?
**The answer:** the two 2026 papers are near twins. They have the same layout, and most questions are copied with new numbers. January 2027 is most likely the same template. The sample paper is a **weaker** guide: its Bayes, binomial and standard-error questions don't appear on either 2026 paper.

> [!tip] The one idea
> Practise the 2026 template. Its big repeating items are the contingency table with missing entries (11–12 marks), IEEE 754 (6), the matrix computations (8–10), eigenvalues from given eigenvectors with P, D and P⁻¹ (22), data type plus level of measurement (6–8), and the sample-size hypothesis question (10).

**Format:** 2024 and 2025 were online (3 hours including upload). January and April 2026 were in person: 2 hours, open book, non-programmable calculator. The mark split was 20/30/25/25 every time.

## Marks per question type

| Type | 2024 | 2025 | Jan 2026 | Apr 2026 | Sample |
|---|---|---|---|---|---|
| **Q1** truth table: satisfying assignments or equivalence | 4 | 5 | **8** | **8** ("if… then" vs "either… or") | 5 |
| DNF: recognise, or write in full DNF | – | 5 | 2 (write) | 2 (recognise) | 5 |
| Boolean circuit with the fewest gates | 6 | – | – | – | – |
| Binary: conversion or arithmetic | (two's complement inside 1a) | 4 (fraction → decimal) | **4 (4-bit subtraction)** | **4 (4-bit subtraction)** | 4 (two's complement) |
| **IEEE 754 single, encode** | 7 (−9.6) | 6 (−0.25) | **6 (0.125)** | **6 (−0.125)** | 6 (1/7) |
| IEEE relative error | 3 | – | – | – | – |
| **Q2** matrix and vector computations | 10 | 10 | **8** | **8** | 10 |
| Eigenvalues from **given** eigenvectors ($A\mathbf v=\lambda\mathbf v$) | – | – | **10** | **10** | – |
| Build $P$ / build $D$ / **explain** $P^{-1}$ by $(P\mid I)$ | – | – | **4/4/4** | **4/4/4** | (D: 3) |
| $D$ + spectral decomposition + eigenvector by Gauss–Jordan | 3+3+6 | – | – | – | – |
| Compute $A$ from $PDP^{-1}$, spectral?, eigenvalues and eigenvectors | – | 2+2+6 | – | – | – |
| SVD | 8 (triplet relations, missing vector) | 10 (same as sample) | – | – | 17 |
| **Q3** data type (categorical / discrete / continuous) + level | 6 | 6 | **8** | **8** | 6 (time series + level) |
| Descriptive statistics, with "is it appropriate?" | 7 (mean, IQR) | 7 (mode, mean, median from a frequency table) | **6 (mode, median, mean of price bands)** | **6 (mean, median, mode of a list)** | 5 (box plot) |
| **Contingency table with missing entries + conditionals** | 12 | 12 | **11** | **11** | – (Bayes 12) |
| Counting | – | – | – | – | 2 |
| **Q4** read a plot | 6 (normal probability) | 6 (is it a CDF?) | **6 (sort scatterplots by r)** | **6 (sort scatterplots by r)** | – |
| Type I / II errors | 6 (define, compare costs) | – | – | – | 4 (count) |
| **Write the hypotheses** | 4 | 3 | **3** | **3** | – |
| **Sample size needed to reject** | – | 7 | **7** | **7** | – |
| Linear model / regression | 9 (slope, intercept, extrapolation) | 9 (estimate line and $R^2$ from a plot) | **9 (compare two price lines)** | **9 (compare two price lines)** | 9 |
| Binomial, standard error, interval | – | – | – | – | 12 |

## What this settles

- **IEEE bias is 127.** Both 2026 papers give the hint "127 is $01111111_2$". David's 128 in the revision session was a slip.
- **SVD** was absent from both 2026 papers. It was in 2024, 2025 and the sample, so it's possible but not likely.
- **Bayes and binomial** appear only on the sample paper. The 2026 version of "probability" is the contingency table.

## Not in the recordings I have

- **Sample size needed to reject** (7 marks on three of the four papers). No lecture transcript shows a method. It is probably from a live session or an exercise sheet. The only route I can see is to rearrange the sheet's $z_{calc}=\dfrac{\bar x-\mu_0}{\sigma/\sqrt n}$, and that is **not from the lecture**.
- **Boolean circuits** (2024 only) and **IEEE relative error** (2024 only).
- The **data type** split (categorical, discrete numerical, continuous numerical) **is** in Stats 1.1 (00:07:39).
