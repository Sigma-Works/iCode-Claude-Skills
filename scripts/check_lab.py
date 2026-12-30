#!/usr/bin/env python3
"""Check that a lab's starter and solution files line up.

    python3 scripts/check_lab.py starter.py solution.py

The starter marks each step "TODO 1:", "TODO 2:" ... and the solution marks the same
steps "SOLUTION 1:", "SOLUTION 2:" ... Python files are also checked for syntax errors.
"""
import re
import sys
from pathlib import Path


def steps(source, word):
    return [int(n) for n in re.findall(rf"\b{word} (\d+):", source)]


def check(starter_path, solution_path):
    starter, solution = (Path(p).read_text(encoding="utf-8") for p in (starter_path, solution_path))
    todos, solved = steps(starter, "TODO"), steps(solution, "SOLUTION")
    problems = []
    if not todos:
        problems.append("starter has no 'TODO 1:' steps")
    if todos != list(range(1, len(todos) + 1)):
        problems.append(f"starter steps are not 1, 2, 3...: {todos}")
    if solved != todos:
        problems.append(f"steps differ: starter {todos}, solution {solved}")
    if "SOLUTION" in starter:
        problems.append("starter contains a SOLUTION")
    if steps(solution, "TODO"):
        problems.append("solution still has a TODO")
    for path, source in ((starter_path, starter), (solution_path, solution)):
        if str(path).endswith(".py"):
            try:
                compile(source, str(path), "exec")
            except SyntaxError as error:
                problems.append(f"{path} line {error.lineno}: {error.msg}")
    return todos, problems


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    found, issues = check(*sys.argv[1:])
    print("\n".join(issues) if issues else f"OK: {len(found)} steps match")
    sys.exit(bool(issues))
