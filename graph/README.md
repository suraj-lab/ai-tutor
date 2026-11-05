# The written structure

One JSON object per line, one line per proposition. The dependency edges are the
whole point: `deps <id>` gives what a fact rests on, in teaching order.

```json
{"id":"de-morgan","claim":"¬(p ∧ q) ≡ ¬p ∨ ¬q and ¬(p ∨ q) ≡ ¬p ∧ ¬q","premises":["connectives-by-table","logical-equivalence"],"module":"BUCI091H7","topic":"4.2 Boolean algebra","source":"lecture 4.2, 00:23:30"}
```

| field | |
|---|---|
| `id` | slug, lowercase, permanent — premises reference it |
| `claim` | the proposition itself, one sentence |
| `premises` | ids this rests on; `[]` means a root |
| `module`, `topic` | `config/course.md` codes and the lecture note's topic, for filtering |
| `source` | where it came from — lecture section and timestamp, so it can be rewatched |

## Commands

```bash
node ~/ai-tutor/scripts/graph.mjs list --module BUCI091H7
node ~/ai-tutor/scripts/graph.mjs list --roots
node ~/ai-tutor/scripts/graph.mjs deps de-morgan
node ~/ai-tutor/scripts/graph.mjs add '{"id":"…","claim":"…","premises":[],"module":"…","topic":"…","source":"…"}'
```

Tests: `node --test ~/ai-tutor/scripts/`

## Structure only — status lives in the vault

No `taught`, no `practised`, no confidence, no score. Those live in each module's
`00 Progress.md`, which is already the human record. Two stores of the same fact
drift, and the one nobody reads is the one that goes stale.

So the division is:

- **graph/** — what depends on what. Machine-readable, queried by `deps`.
- **the Obsidian vault** — how it's going. Status, weak spots, what needs
  re-practising, in `~/Documents/Obsidian Vault/Learning/<Module>/`.

## Honest limits

- **No extractor.** Rows are written by the `teach` skill at the end of a strand,
  from what the session actually landed. There is no pipeline that mines the
  notes; upstream has one, and it is weeks of work for a gain `rg` mostly covers.
- **No status querying.** "What should I practise?" is still `00 Progress.md`
  plus `rg` over the vault, then `deps` to find the premise underneath a target
  that keeps failing.
- **No UI.** `list` and `deps` print text. That's the whole reader.
