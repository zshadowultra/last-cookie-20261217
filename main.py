"""Entry for make.fun bounty u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47."""
import os

ENTRY = "I ate the last Christmas cookie to destroy the evidence; it was beside the six mince pies I'd already finished."


def main():
    # Gate: one line, 1-120 characters, UTF-8 text.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip()
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
