"""Write one self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = (
    "Sleep app says I got zero sleep last night "
    "because I took the tracker off to sleep better"
)


def main() -> None:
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
