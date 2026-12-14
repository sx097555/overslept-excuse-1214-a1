"""Write the one-line oversleeping excuse to /output/entry.txt."""

import os

ENTRY = (
    "My cat sat on my alarm and snoozed it with his butt; "
    "I don't overrule a decision made that confidently."
)

assert 1 <= len(ENTRY) <= 120


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
