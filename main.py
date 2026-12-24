from pathlib import Path


def main() -> None:
    """Write the competition entry line to /output/entry.txt."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    entry = "I don't need coffee, sleep, or equity—just sudo privileges and a chair that doesn't scream in binary."
    output_path.write_text(f"{entry}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
