"""Best One Line of Python — a 33-character quine.

The entry is a single line of Python that, when run, prints itself
byte for byte: a program that describes itself. It is one expression,
no semicolons: a walrus assignment binds the template string to t,
then %-formatting rebuilds the line — %r for the repr of the string,
%% for a literal percent sign — so the output is the source itself.
"""

import os

ENTRY = "print((t:='print((t:=%r)%%t)')%t)"


def main() -> None:
    output = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
