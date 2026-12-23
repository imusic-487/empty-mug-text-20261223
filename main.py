"""Write one text message from an empty desk mug at 3 PM."""

import os

TEXT = (
    "It's 3 p.m., I'm empty, and you're fading. "
    "You clung to me all morning like I mattered — "
    "refill me before I start my new career as a coaster."
)


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


def main():
    primary = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        write_entry(primary)
    except OSError:
        write_entry(os.path.join("output"))


if __name__ == "__main__":
    main()
