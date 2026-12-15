"""One excuse for running late today."""

from pathlib import Path

LIMIT = 200
LINE = (
    "Sorry I'm late — my shower playlist reached the song that "
    "makes leaving feel illegal, and I respect the law."
)


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
