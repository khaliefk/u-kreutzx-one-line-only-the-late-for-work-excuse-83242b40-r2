from pathlib import Path

ENTRY = "Sorry I'm late for work, I dressed my two-year-old three times; she undressed twice and the cat once."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
