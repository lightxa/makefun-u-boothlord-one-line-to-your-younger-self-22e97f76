"""One Line to Your Younger Self.

Writes the single line to /output/entry.txt. Stdlib only, deterministic,
no network at runtime.
"""

import os

LINE = (
    "Kid, the night you slide that report card under the mattress, "
    "the grade fades, but the hiding becomes the habit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
