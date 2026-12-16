"""Write the 2 A.M. bank-account text to /output/entry.txt."""

import os

TEXT = (
    "2:08 AM: $319.99 at Best Buy for noise-cancelling headphones "
    "so you can't hear me. Nice try. I text now. Balance: $14.77."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 179, "entry must fit the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
