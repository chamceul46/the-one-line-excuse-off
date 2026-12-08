"""Entry program for the make.fun bounty "The One-Line Excuse-Off".

Writes the excuse line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY_TEXT = (
    "Flushing the Redis cache resolved 100% of stale-data alerts by "
    "converting them into database timeouts, which belong to a "
    "different team."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY_TEXT.encode("utf-8")
    assert 1 <= len(ENTRY_TEXT) <= 180, "excuse must fit the 180-character gate"
    with open(path, "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
