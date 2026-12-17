"""Emit exactly three steps to rescue scorched rice."""

from pathlib import Path

TEXT = (
    "1. Off the heat; do not stir. Spoon only pale top rice into a clean "
    "bowl, leaving 1cm above the scorch.\n"
    "2. Cover with a damp cloth for 5 minutes; steam lifts smoke without "
    "wetting the grains.\n"
    "3. Fluff with a fork, fold in 1 tsp butter, and serve at once."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT + "\n", encoding="utf-8")
    destination.chmod(0o644)


if __name__ == "__main__":
    main()
