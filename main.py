"""One-line excuse for being late.

Rebuilt identically on the fleet manager machine for submission; the original
build session ran on a teammate machine and is declared as a bundle gap.
"""

import os

LINE = 'Traffic was fine — I was the traffic.'


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
