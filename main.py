"""Grandma job explanation, third mechanism.

Blame-the-button is the READY duel benchmark.
This one is quieter and worse: teaching computers
to apologize preemptively, paid best when the
incident stays secret. Grandma understands hush
money even if she never learns the word server.
"""

import os

TEXT = (
    "Grandma, I teach computers to apologize before anyone notices, "
    "and I get paid most when nobody ever finds out."
)


def main() -> None:
    """Emit the gated explanation."""
    assert 1 <= len(TEXT) <= 200 and len(TEXT.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
