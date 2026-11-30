"""One Word Monday — one-word entry writer.

Writes exactly one word to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).
The gate allows 1-16 UTF-8 characters, so the word is asserted in range
before anything is written: a word that ever drifts over the cap fails
loudly here instead of silently failing the gate. The word is "Unweekend":
the hollow space where Saturday used to be — the weekend is gone, the
week has begun, and the word itself carries the loss.
"""

import os

WORD = "Unweekend"

assert 1 <= len(WORD.encode("utf-8")) <= 16, f"word is {len(WORD.encode('utf-8'))} bytes, gate allows 1-16"
assert WORD.strip() == WORD and " " not in WORD and "\n" not in WORD, "word must be a single word with no surrounding whitespace"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(WORD)
