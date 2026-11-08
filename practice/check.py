"""Codio-style checker for practice exercises.

Usage: python practice/check.py <any file inside an exercise folder>

An exercise folder holds:
  task.md     the question, verbatim
  main.py     the learner's program
  cases.json  [{"name": ..., "input": "...", "expected": "..."}]

Each case runs main.py with the input on stdin and compares stdout with the
expected output. Trailing spaces on each line and trailing blank lines are
ignored; everything else must match exactly, as in Codio.

The results are also written to practice/.last-check.json so the tutor can
read them.
"""
import datetime
import json
import os
import subprocess
import sys
from pathlib import Path

TIMEOUT_SECONDS = 5
MAX_LINES = 30
PRACTICE_DIR = Path(__file__).resolve().parent
RESULTS_FILE = PRACTICE_DIR / ".last-check.json"


def normalise(text):
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return lines


def shorten(text):
    lines = text.split("\n")
    if len(lines) <= MAX_LINES:
        return text
    return "\n".join(lines[:MAX_LINES]) + f"\n... ({len(lines) - MAX_LINES} more lines)"


def find_exercise(path):
    folder = path if path.is_dir() else path.parent
    while folder != PRACTICE_DIR and folder != folder.parent:
        if (folder / "cases.json").exists():
            return folder
        folder = folder.parent
    return None


def run_case(program, case):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    try:
        done = subprocess.run(
            [sys.executable, str(program)],
            input=case.get("input", ""),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=TIMEOUT_SECONDS,
            cwd=program.parent,
            env=env,
        )
    except subprocess.TimeoutExpired:
        return {"passed": False, "got": "", "error": f"no answer after {TIMEOUT_SECONDS} s (a loop that never ends?)", "timed_out": True}
    got = shorten(done.stdout)
    if done.returncode != 0:
        error = done.stderr.strip()
        last = error.splitlines()[-1] if error else f"exit code {done.returncode}"
        return {"passed": False, "got": got, "error": last}
    return {"passed": normalise(done.stdout) == normalise(case["expected"]), "got": got, "error": ""}


def show(text):
    text = text.rstrip("\n")
    return "\n".join("      | " + line for line in text.split("\n")) if text else "      | (nothing)"


def stop(message):
    print(message)
    return 2


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    RESULTS_FILE.unlink(missing_ok=True)
    if len(sys.argv) != 2:
        return stop("Usage: python practice/check.py <file in an exercise folder>")
    exercise = find_exercise(Path(sys.argv[1]).resolve())
    if exercise is None:
        return stop("No cases.json found. Open a file inside a practice/<exercise>/ folder, then run Check again.")
    program = exercise / "main.py"
    if not program.exists():
        return stop(f"main.py not found in {exercise.name}/. Write your program in main.py.")
    try:
        cases = json.loads((exercise / "cases.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as problem:
        return stop(f"cases.json in {exercise.name}/ could not be read: {problem}")

    print(f"Checking {exercise.name}/main.py against {len(cases)} cases\n")
    results = []
    for number, case in enumerate(cases, 1):
        result = run_case(program, case)
        result.update(name=case.get("name", f"case {number}"), input=case.get("input", ""), expected=case["expected"])
        results.append(result)
        mark = "PASS" if result["passed"] else "FAIL"
        print(f"[{mark}] {number}. {result['name']}")
        if not result["passed"]:
            print("    input:")
            print(show(result["input"]))
            print("    expected:")
            print(show(result["expected"]))
            print("    got:")
            print(show(result["got"]))
            if result["error"]:
                print(f"    error: {result['error']}")
        print()
        if result.get("timed_out"):
            print("Stopped: the program never finished, so the other cases were not run.\n")
            break

    passed = sum(1 for r in results if r["passed"])
    print(f"{passed}/{len(cases)} passed" + ("  - all checks passed!" if passed == len(cases) else ""))

    RESULTS_FILE.write_text(json.dumps({
        "exercise": exercise.name,
        "checked_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "passed": passed,
        "total": len(cases),
        "code": program.read_text(encoding="utf-8", errors="replace"),
        "cases": results,
    }, indent=2), encoding="utf-8")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    sys.exit(main())
