"""Write the one-sentence debugging rule to /output/entry.txt.

Final: target the false fix -- the bug that merely "passes now" after
a change nobody proved touched the cause, so it returns later in
production. Tightened from a plainer draft so the trap is named up
front ("passes now"), the move is one concrete loop (a command that
makes it fail on demand, fix until it passes, revert and watch it
fail), and the close is a recall hook: no toggle, no cause found.
"""

import os

RULE = (
    "If a bug merely 'passes now,' distrust it: write one command that "
    "makes it fail on demand, fix until it passes, then revert the fix "
    "and watch it fail—no toggle, no cause found."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
