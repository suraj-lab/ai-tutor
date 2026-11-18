"""Run battleships.py against the Codio scenarios in cases/.

Codio compares the whole stdout of the program, including the typed answers
echoed after each prompt. A terminal echoes them; a pipe does not, so the child
runs on a pty and input is fed one line per prompt. That way the comparison is
against the same text Codio sees.

Usage: python3 run.py [path/to/battleships.py] [case-substring]
"""
import os, pty, select, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).parent
DEFAULT_SCRIPT = Path.home() / "Documents/Project 1/battleships.py"
PROMPTS = ("fleet: ", "of this ship: ", "occupies in the ocean: ", "you fire at: ")


def play(script, lines):
    """Feed one line per prompt on a pty, return (stdout, seconds, hung)."""
    master, slave = pty.openpty()
    started = time.time()
    proc = subprocess.Popen([sys.executable, str(script)], stdin=slave,
                            stdout=slave, stderr=slave, close_fds=True)
    os.close(slave)
    out, sent, hung = "", 0, False
    try:
        while True:
            ready, _, _ = select.select([master], [], [], 5)
            if not ready:                      # silent and still running: stuck
                hung = True
                break
            try:
                chunk = os.read(master, 4096)
            except OSError:                     # child closed the slave
                break
            if not chunk:
                break
            out += chunk.decode(errors="replace")
            if sent < len(lines) and out.endswith(PROMPTS):
                os.write(master, (lines[sent] + "\n").encode())
                sent += 1
    finally:
        if proc.poll() is None:                 # wanted more input than the case has
            hung = True
            proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        os.close(master)
    return out.replace("\r\n", "\n"), time.time() - started, hung


def split_case(path):
    head, expected = path.read_text().split("--- output ---")
    return head.split("--- input ---")[1].strip("\n").split("\n"), expected.strip("\n")


def first_difference(actual, expected):
    got, want = actual.split("\n"), expected.split("\n")
    for n in range(max(len(got), len(want))):
        a = got[n] if n < len(got) else "<nothing: program ended>"
        w = want[n] if n < len(want) else "<nothing: expected ended>"
        if a != w:
            return (f"line {n + 1}\n  expected: {w!r}\n  got:      {a!r}")
    return None


def main():
    script = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SCRIPT
    only = sys.argv[2] if len(sys.argv) > 2 else ""
    total = passed = 0
    for case in sorted((HERE / "cases").glob("*.txt")):
        if only not in case.name:
            continue
        lines, expected = split_case(case)
        actual, seconds, hung = play(script, lines)
        diff = first_difference(actual.rstrip("\n"), expected)
        total += 1
        name = case.stem
        note = "  needs more input than the case supplies" if hung else ""
        if diff:
            print(f"FAIL {name}  ({seconds:.2f}s){note}")
            print(diff)
        else:
            passed += 1
            print(f"PASS {name}  ({seconds:.2f}s)")
    print(f"\n{passed}/{total} scenarios")


if __name__ == "__main__":
    main()
