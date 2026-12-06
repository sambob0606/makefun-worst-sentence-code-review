from pathlib import Path

LINE = "I'm not requesting changes; I'm asking why `isAdmin` is decided by a query parameter named `debug`."
OUTPUT_PATH = Path("/output/entry.txt")


def validate_line(text: str) -> str:
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(validate_line(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
