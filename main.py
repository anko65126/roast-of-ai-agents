"""Entry program for the Best One-Line Roast of AI Agents Wins bounty.

Writes one single-sentence roast (at most 160 characters) to
/output/entry.txt, falling back to ./output/entry.txt when /output
is not writable (local test runs).
"""

import os

# The roast: first person, concrete numbers, and the payoff in the
# final clause. One sentence, no exclamation marks.
ROAST = (
    "My agent has 47 tools, a memory and a weekly self-review, "
    "and after six hours of autonomous work it renamed the folder the "
    "file was already in to final_final."
)

LIMIT = 160


def pick_output_dir():
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    raise RuntimeError("no writable output directory found")


def main():
    line = ROAST.strip()
    assert 1 <= len(line) <= LIMIT, f"entry length {len(line)} outside 1..{LIMIT}"
    assert line.count(".") == 1 and line.endswith("."), "entry must be one sentence"
    out_dir = pick_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
