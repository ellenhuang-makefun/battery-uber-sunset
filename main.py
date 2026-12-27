"""Battery at 12 percent: saved for the Uber home, spent on a sunset.

Prints the entry and writes it to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

ENTRY = (
    "I saved 12% for your Uber home, you spent it filming a sunset. "
    "Enjoy the walk."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return path


def main():
    assert 1 <= len(ENTRY) <= 140
    path = write_entry(output_dir())
    assert os.path.getsize(path) == len(ENTRY.encode("utf-8"))
    print(ENTRY)


if __name__ == "__main__":
    main()
