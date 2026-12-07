# Quantum One-Liner Sprint entry.
# Crosstalk lets one qubit copy its neighbour's instruction, and the
# identical homework lands both of them in detention.

ENTRY = (
    "I'm curious how crosstalk let Qubit 5 copy Qubit 4's instruction; "
    "now both are in detention for handing in identical homework."
)


def main() -> None:
    # Deterministic: same bytes on every run, no network, no randomness.
    # The entry text above is the whole program output, written as-is.
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
