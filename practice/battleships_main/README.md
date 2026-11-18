# battleships main() checks

Codio compares the whole stdout of `battleships.py`, and its diff tells you nothing when
the output is empty. This runs the five published scenarios offline and shows the first
line that differs.

```bash
python3 practice/battleships_main/run.py                     # uses ~/Documents/Project 1/battleships.py
python3 practice/battleships_main/run.py path/to/battleships.py 05-   # one case only
```

Each `cases/*.txt` holds the scenario's input lines and the expected output verbatim from
Codio (points in the filename's sibling notes: 3%, 7%, 10%, 15%, 20%).

Input is fed one line per prompt on a pty, because a terminal echoes the typed answer and
Codio's expected output includes that echo. A pipe would not reproduce it.

`01-several-destroyers` passes against `prototype_battleships.py`, so the expected text and
the harness are known-good. The other four fail there on purpose: the prototype hardcodes
two ships, always reads `"D"` and allows a single placement retry.
