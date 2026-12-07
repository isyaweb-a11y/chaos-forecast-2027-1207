"""The 2027 Chaos Forecast Open: one vivid forecast line, at most 140 chars."""

import os

ENTRY = (
    "In March 2027 the corner shop's rice shelf stands empty, eggs cost "
    "an hour's wage, and neighbours whisper: \"We queued for bread again.\""
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
