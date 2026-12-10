"""The Printer Excuse Open — make.fun entry.

Writes one excuse line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, standard library only, no network.
"""

import os
import tempfile

MAX_CHARS = 160

ENTRY = (
    "The printer didn\u2019t break. It sensed the deadline, looked at the "
    "queue, and died doing what it loved: refusing to participate."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} outside gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod(tmp, 0o644)  # grader reads as another user: chmod before rename
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
