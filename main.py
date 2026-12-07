# Quantum One-Liner Sprint entry.
# Electrons refuse to share one state; postdocs refuse to share one chair.
# The quantum computer is curious about the difference.

ENTRY = "I'm curious why electrons refuse one state while postdocs claim one chair."


def main() -> None:
    # Deterministic: same bytes on every run, no network, no randomness.
    # The entry text above is the whole program output, written as-is.
    # One line, one chair: the file holds exactly the entry and nothing else.
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
