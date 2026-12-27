"""Fish at 12:03 Perfumes Till Friday.

Writes one ultra-polite rule for the shared office microwave to
/output/entry.txt. Deterministic, standard library only, no
network, no randomness: the same bytes on every run, inside
the 160-character gate.
"""

import os

# Warm, blameless, and specific: a 12:03 fish lunch perfumes the
# whole floor until Friday, so the salmon is asked, kindly, to
# work from home instead. The wording is kept at 141 characters
# so it stays comfortably inside the 160-character gate while
# naming the exact time that causes the problem.
LINE = (
    "With gratitude: fish reheated at 12:03 perfumes the floor "
    "till Friday, so please let the salmon work from home - "
    "it has earned the quiet too."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
