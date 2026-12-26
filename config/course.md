# Course: MSc Data Science and AI — Birkbeck (part-time, 2 years, Oct start)

Teach from what the lectures cover. Lecture files live in `lectures/<module-code>/`.
Source: Birkbeck programme specification 2026-27 (public). Moodle content not yet included.

## Year 1
| Code | Module | Credits | Term |
|---|---|---|---|
| BUCI063H7 | Principles of Programming | 15 | 1 |
| BUCI091H7 | Analytical Foundations of Data Science | 15 | 1 |
| BUCI042H7 | Data Analytics using R | 15 | 2 |

## Year 2
| Code | Module | Credits | Term |
|---|---|---|---|
| COIY061H7 | Data and Knowledge Management | 15 | 1 |
| BUCI057H7 | Data Science Techniques and Applications | 15 | 3 |
| BUCI058D7 | MSc Data Science Project | 60 | proposal Apr, work over summer |

## Year 1 or 2 (student's choice)
| Code | Module | Credits | Term |
|---|---|---|---|
| BUCI077H7 | Applied Machine Learning | 15 | 2 |
| COIY064H7 | Natural Language Processing | 15 | 3 |
| COIY065H7 | Neural Networks and Deep Learning | 15 | 3 |

## Lectures so far
Each video has a timestamped transcript `<video>.txt` beside it (`scripts/transcribe.sh`).

**BUCI091H7** — linear algebra part. File prefix `21` = session 2.1 (section 2, part 1).
- 1.1 vectors (+ slides `11-vectors.pdf`), 1.2 geometry, 1.3 matrices
- 2.1 systems of linear equations, 2.2 Gauss–Jordan, 2.3 eigenvectors
- 3.1 matrix multiplication and inverses, 3.2 eigendecomposition, 3.3 singular value decomposition (no slides PDFs yet; key slides were read from video frames)
- 4.1 logic (propositions, connectives, truth tables), 4.2 Boolean algebra (laws, De Morgan, DNF). No 4.3 in the downloads yet.
- Lecture 5 parts 1-3: number representation (binary, signed integers and fractions, floating point).
- **Week 6 Statistics (downloaded 11/11):** `Stats 1.1` (what statistics is, observations and variables, levels of measurement), `Stats 1.2` (histograms, shape, scatter plots, deceptive graphs), `Stats 1.3` (mean/median/mode, spread, quartiles, correlation, skewness). Embedded subtitles extracted to `Stats 1.x_default.txt` beside the videos; key slides read from video frames. Later weeks (per the lecturer): 7 probability and Bayes, 8 distributions and estimation, 9 hypothesis testing and regression. Notes 19-22.
- **Statistics section 2, probability (downloaded 19/11, videos in `~/Downloads/Sec 2_*.mp4`):** `Sec 2_1` (random experiments, sample spaces, events, three ways to assign probability, law of large numbers), `Sec 2_2` (complement, addition and multiplication laws, conditional probability, odds, independence), `Sec 2_3` (contingency tables, marginal/joint/conditional, tree diagrams), `Sec 2_4` (Bayes' theorem, counting, permutations and combinations). Embedded subtitles extracted to `Sec 2_x_default.txt`; slides 4-63 read from video frames. Notes 23-27 and four worksheets.
- **Statistics sections 3 and 4 (downloaded 30/11, `~/Downloads/Sec_ 3.x`, `Sec 4_x`):** `Sec 3_1` (random variables, discrete distributions, uniform, binomial), `Sec 3_2` (continuous distributions, normal, z table), `Sec 3_3` (sampling, estimators, standard error, central limit theorem), `Sec 4_1` (hypothesis-testing concepts, errors, tails), `Sec 4_2` (worked z-test, p-value, confidence interval), `Sec 4_3` (correlation test, simple regression, R-squared). Embedded subtitles extracted to `Sec 3_x_default.txt` / `Sec 4_x_default.txt`; slides 4-84 read from video frames. Notes 28-33. Later weeks not downloaded yet.
- **Revision Session EVENING (10/12, downloaded 26/12, `~/Downloads/Analytical Foundations of Data Science Revision Session - EVENING-...mp4`):** Felix (Q1a-b, Q2) and David (Q1c-d, Q3, Q4) solve the sample paper. Embedded subtitles extracted to `Revision Session EVENING_default.txt`. On-screen working = `AFoDSSampleExam_annotated.pdf` (Felix) and `part-time worked examples.docx` (David). Folded into note 34 (exam crib sheet).

**BUCI063H7** — Python. Filenames carry no numbers; topics inferred from what the lecturer says.
- Topic 1: simple data types, arithmetic & Boolean expressions → variables, assignments, input & output → programming with conditions
- Topic 2: loops, functions (order within topic unconfirmed)
- Topic 3: 3.1 objects, methods & mutation → 3.2 lists & sets → dictionaries, tuples & strings (3.3 likely)
- Topic 4: 4.1 data types and memory (stack vs heap) → 4.2 aliasing, copy & deep copy → 4.3 functions and memory (call by value / call by reference). Transcribed 25/10 on the laptop with whisper.cpp CUDA (43 min of audio in 180 s).
- New recordings downloaded 09/11: **Files**, **Modules and exceptions**, **Type hints basics**. Exact course-topic numbers unconfirmed. Embedded subtitles extracted to `lectures/BUCI063H7/<recording stem>.txt`; selected on-screen code verified from video frames. Notes 28–30 and corresponding worksheets are prepared, not yet taught. For Battleships, draw on the entire course so far rather than forcing direct links to these three lectures. Keep project exercises hints-only and the guide's interface unchanged.
- **Further recordings prepared: functional programming.** Four videos in `~/Downloads/`: **Functional programming and list comprehension expressions**, **Higher order functions**, **Iterators**, **Map, filter and other built-in higher-order functions**. Dependency order: comprehensions → higher-order functions → iterators → built-ins. Embedded subtitles extracted to `lectures/BUCI063H7/`; complete tracks read and 36 selected video frames inspected (not uninterrupted playback). Notes 45–48, four blank worksheets and note 49's teaching plan are prepared, not taught. Source hashes, exact frame times, checked source discrepancies and runnable verification are in `lectures/BUCI063H7/functional-review/`. Exact official topic numbering is not inferred from note numbering.
