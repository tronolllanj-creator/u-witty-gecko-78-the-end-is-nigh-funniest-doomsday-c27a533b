"""Write a fun doomsday prediction to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry names a specific end-of-the-world date and pairs it with a
short, surprising reason in a single readable line. The prediction is
a fixed constant so the output is deterministic.
"""

import os

MESSAGE = "April 14 2027: the Earth sends a breakup text to the Moon, the Moon replies only emoji, all momentum is lost\n"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    output_path = os.path.join(output_dir, "entry.txt")

    # Gate: entry.txt is 1-200 chars, UTF-8, not only whitespace (judge reads it pairwise).
    content = MESSAGE
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("entry content invalid")

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

    print(f"{output_path} {len(content)}")


if __name__ == "__main__":
    main()
