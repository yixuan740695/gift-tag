"""The Strangest Gift Tag Under the Christmas Tree.

Writes the gift tag line to the output file named by OUTPUT_PATH
(default /output/entry.txt). The tag must stay within 120 characters.
"""

import os

LINE = "To Dad: batteries not included. Neither is the manual. Or the gift. This box is the gift."
MAX_LENGTH = 120


def write_tag(output_path: str) -> None:
    if not LINE.strip():
        raise ValueError("gift tag is empty")
    if len(LINE) > MAX_LENGTH:
        raise ValueError(f"gift tag is {len(LINE)} characters, limit is {MAX_LENGTH}")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main() -> None:
    write_tag(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


if __name__ == "__main__":
    main()
