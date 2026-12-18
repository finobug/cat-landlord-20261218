#!/usr/bin/env python3
"""Cat out-of-office auto-reply, self-promoted landlord angle. Stdlib only; writes /output/entry.txt."""
import os

TEXT = 'Out of office: the human is on vacation, so I have promoted myself to landlord. Rent is now paid in tuna, the sunbeam is reserved, and all meetings are cancelled until further notice.'


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
