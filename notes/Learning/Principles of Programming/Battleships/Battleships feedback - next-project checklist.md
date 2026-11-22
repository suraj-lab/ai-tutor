---
topic: "Battleships feedback: next-project checklist"
source: "Codio AI feedback supplied by the learner"
---
# Battleships feedback: next-project checklist

Related: [[Battleships lessons]] · [[27 Codio - Battleships]]

## Outcome and strengths

Codio AI reported that the solution passed all tests. We have not independently rerun those tests for this note.

Keep using:
- Sets for efficient membership checks, loops and early returns.
- Clear placement checks: an occupied set and the four horizontal/vertical neighbours express the adjacency rule. Diagonal contact is allowed.
- Copies of hit sets when predicting a sinking shot, so prediction does not change the original hits.

## Checklist for the next project

Use these points during review of the learner's own implementation. Do not rewrite the completed Battleships project just to apply them.

- [ ] **Reuse existing helpers.** Keep a shared rule in one place rather than repeating its condition across functions.
- [ ] **Combine equivalent branches.** Group cases that produce the same result, while preserving input validation and required behaviour.
- [ ] **Name variables for their roles.** Prefer names such as `column_count`, `row_count` and `other_square` over `count`, `row` or `h` when the shorter name hides the purpose.
- [ ] **Distinguish prediction from mutation.** Copy mutable data for a hypothetical result; document functions that change their inputs in place.
- [ ] **Use built-in copying where appropriate.** For a set of coordinate tuples, `.copy()` replaces a manual copying loop. Assignment alone creates another reference to the same set.
- [ ] **Store a repeated result.** Call a lookup or prediction once and reuse its returned value when the state has not changed.
- [ ] **Explain intent in comments.** Replace development-history comments such as “Copy and pasting…” with the reason for the code, or remove them if the code is clear.
- [ ] **Check formatting and assignment contracts.** Use four-space indentation and spaces around operators. Preserve exact prompts, required function interfaces and the assignment's required final line.
- [ ] **Prefer readability over unnecessary optimization.** A small nested loop over a five-square ship is acceptable if it makes the reasoning clear.

## Battleships examples behind the checklist

| Area | Codio AI's recommendation |
|---|---|
| `ship_from_input` | Combine battlecruiser rotations 0/180 and 90/270, since each pair repeats the same shape. Use an `else` for the second pair only if validation already limits rotations to the allowed values. |
| `is_sunk` | Keep the working row/column counting approach, but clarify the variable names. Readability matters more than optimizing this five-square case. |
| `is_water`, `what_hit`, `what_sunk`, `update_fleet` | Reuse `what_hit` for the repeated hit lookup. For example, water means `what_hit(...) is None`; an update uses the returned ship if it is not `None`. |
| `what_sunk` | Use `temp_hits = ship[2].copy()`, then add the proposed coordinate to that copy. `temp_hits = ship[2]` would alias the original set and change it during prediction. |
| `update_fleet` | Document that it changes the supplied fleet in place. A tuple's elements cannot be reassigned, but a set contained inside a tuple can still change. Record a hit on the existing hit set. |
| `main` | Store `sunk_ship = what_sunk(r, c, fleet)` and reuse it for the check and message. Keep the prediction before updating the fleet. |

## Tutor reminder

At the next programming project, revisit this checklist during planning and code review. Ask the learner to identify repeated rules, explain which operations mutate data, and suggest clearer names before offering changes. Keep the learner responsible for writing their implementation.
