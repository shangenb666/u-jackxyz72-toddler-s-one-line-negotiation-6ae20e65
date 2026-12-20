"""Entry for the make.fun bounty: Toddler's One-Line Negotiation.

One line, at most 120 characters, that a toddler says while negotiating
bedtime with a parent. The voice is a real toddler's: the classic
"five more minutes" opener, the moon recruited as a witness who is
not sleepy either, toddler grammar ("an'", "waked up"), and a closing
argument built on precedent that already happened — yesterday two
stories were read and the morning still turned out happy.
"""

import os

ENTRY = (
    "Five more minutes, Mama — the moon's not sleepy yet, an' "
    "yesterday you read TWO stories an' I still waked up happy!"
)


def main() -> None:
    """Write the entry line to /output/entry.txt and echo it to stdout.

    The gate reads /output/entry.txt (UTF-8, 1-120 characters); the
    extensionless copy is a harmless fallback for other harnesses.
    """
    for path in ("/output/entry.txt", "/output/entry"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
