"""Name Santa's backup reindeer in one line at /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Meet Plan Bambi, Santa's backup reindeer \u2014 benched since "
    "Rudolph got famous, nose tragically normal."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
