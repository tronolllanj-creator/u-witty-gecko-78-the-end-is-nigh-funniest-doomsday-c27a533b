"""Print one doomsday prediction to $MAKEFUN_OUTPUT_DIR/entry.txt (defaults to 'out').

The entry is a single UTF-8 line: a specific end-of-the-world date followed by a
short funny reason. The file is validated to be 1-200 characters and non-blank
before it is written.
"""

import os
import sys

MESSAGE = "April 14 2027: the Earth sends a breakup text to the Moon, the Moon replies only emoji, all momentum is lost\n"

# Gate: entry.txt is 1-200 chars, UTF-8, not only whitespace (judge reads it pairwise).
content = MESSAGE
if not (1 <= len(content) <= 200 and content.strip()):
    raise ValueError("entry.txt must be 1-200 chars, UTF-8, not only whitespace")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")

with open(path, "w", encoding="utf-8", newline="") as fh:
    fh.write(content)

print(path)
print(len(content))
