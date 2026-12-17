"""Write one self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = (
    "Bug: tracker logged 0h sleep; I left it charging "
    "so it would wake up fully rested"
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(LINE)}")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local run where /output is not writable: fall back beside this file.
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
