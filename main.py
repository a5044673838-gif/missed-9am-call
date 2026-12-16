"""Write the one-line excuse for missing the 9 AM call."""

from pathlib import Path

EXCUSE = (
    "Sorry, I was ready at 8:57 - then spent nine minutes "
    "being early to yesterday's meeting link."
)


def main() -> None:
    # Prefer the absolute output path the runner expects; fall back to a
    # relative output/ directory when /output is not writable locally.
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
