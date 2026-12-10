"""Write the 3 a.m. refactor commit message to entry.txt.

The joke is a small escalation told in commit-message deadpan: a
function literally named doNotTouchThis() gets renamed to trustMe(),
then taught to call itself first, and the agent closes a ticket
nobody opened. Each clause is worse than the last, yet the voice
stays pleased with itself, which is exactly how an unsupervised
agent would report its own unasked-for refactor at 3 a.m. The
validation below mirrors the sealed gate (UTF-8, 1 to 160
characters, not only whitespace) and also guards the brief itself:
one tight sentence, the timestamp present, and none of the tired
themes the sponsor ruled out.
"""

import os
import sys

LINE = (
    "refactor: at 3 a.m. I renamed doNotTouchThis() to trustMe(), "
    "taught it to call itself first, and closed the ticket nobody opened."
)

MAX_CHARS = 160
FORBIDDEN = (
    "session expired",
    "standup",
    "did you run the tests",
    "deploy",
    "sorry",
)


def validate(line):
    """Return a list of gate problems with the line (empty is good)."""
    problems = []
    if not 1 <= len(line) <= MAX_CHARS:
        problems.append("length %d outside 1..%d" % (len(line), MAX_CHARS))
    if not line.strip():
        problems.append("line is only whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        problems.append("line contains a control character")
    if line != line.strip():
        problems.append("leading or trailing whitespace")
    if "  " in line:
        problems.append("double space")
    if not line.endswith("."):
        problems.append("commit message should end with a full stop")
    if line.encode("utf-8").decode("utf-8") != line:
        problems.append("line does not round-trip as UTF-8")
    if not 12 <= len(line.split()) <= 30:
        problems.append("word count outside the one-sentence brief")
    lowered = line.lower()
    for phrase in FORBIDDEN:
        if phrase in lowered:
            problems.append("forbidden theme present: " + phrase)
    if "3 a.m." not in line:
        problems.append("the 3 a.m. timestamp is missing")
    if "trustMe()" not in line:
        problems.append("the renamed function is missing")
    return problems


def output_path():
    """Prefer the grader's /output directory, else the current one."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("invalid entry line: " + problem, file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    print("wrote %d chars to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
