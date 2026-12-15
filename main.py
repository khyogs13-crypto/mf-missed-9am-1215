"""One-line excuse for missing the 9 AM call: rice-cooker soup."""

from pathlib import Path

ENTRY = (
    "Sorry, at 8:57 my toddler hid my phone in the rice cooker; "
    "by 9:04 we were both staring at it, warm, like soup."
)
MAX_CHARS = 120


def validate(text: str) -> str:
    line = text.strip()
    if not line or "\n" in line:
        raise ValueError("entry must be one non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def output_path() -> Path:
    primary = Path("/output/entry.txt")
    if primary.parent.is_dir():
        return primary
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    line = validate(ENTRY)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
