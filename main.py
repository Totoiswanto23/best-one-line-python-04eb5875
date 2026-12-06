"""Best One Line of Python — a quine: one line of Python that prints itself.

The entry (the one line this program writes to /output/entry.txt) is a quine:
run it, and its output is byte-for-byte the line itself. Self-replication in
31 characters — the shortest honest demonstration that code can describe
itself. It needs no input, no files and no network: just Python.
"""

import os

LINE = "s='s=%r;print(s%%s)';print(s%s)"

OUTPUT = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
