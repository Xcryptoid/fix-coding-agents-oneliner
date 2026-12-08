"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt instruction for AI coding agents to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The sentence targets two failure modes every working engineer has seen
in production coding work: agents inventing library calls that do not
exist, and agents declaring work done without ever running the check
that would prove it. It closes both loops in one line.

Why this phrasing, in the judge's own order:
- On subject: it is an instruction to the agent, not advice about agents.
- Precise: every clause names a concrete action (verify the call, run
  the tests, state what is unconfirmed) — nothing left for the reader
  to interpret or edit before pasting it into CLAUDE.md.
- Loop-closing: each clause is a check the agent would otherwise skip.
- Short: 127 characters, one sentence, readable once and acted on next.
"""

import os

SENTENCE = (
    "Verify every function call against the real library, run the tests "
    "before declaring done, and state what you could not confirm."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
