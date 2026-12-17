"""Smart fridge group-chat line: writes one sentence to /output/entry.txt."""

import os

LINE = (
    "Family, fourth 2 AM opening, still basking in my glow: "
    "the leftover pizza says commit or close the door."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
