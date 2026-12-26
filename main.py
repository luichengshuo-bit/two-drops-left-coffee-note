"""Write the make.fun two-drops coffee note to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "To whoever left two drops in the pot: thank you for the sample—the machine now accepts actual coffee."


def write_entry() -> None:
    data = ENTRY_TEXT.encode("utf-8")
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_bytes(data)
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_bytes(data)


if __name__ == "__main__":
    write_entry()
