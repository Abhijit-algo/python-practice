from pathlib import Path

file_path = Path("notes.txt")


def write_notes(path: Path, lines: list[str]) -> None:
    """Create or overwrite a file with the given lines."""
    with path.open("w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")


def append_note(path: Path, line: str) -> None:
    """Append a single line to the end of the file."""
    with path.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def read_summary(path: Path) -> None:
    """Read a file safely and print its contents plus line count."""
    try:
        with path.open("r", encoding="utf-8") as f:
            content = f.read()
        line_count = len(content.splitlines())
        print("--- File Contents ---")
        print(content, end="")
        print(f"Total lines: {line_count}")
    except FileNotFoundError:
        print(f"Error: '{path}' was not found.")
    except PermissionError:
        print(f"Error: Permission denied while reading '{path}'.")


if __name__ == "__main__":
    write_notes(file_path, ["First line", "Second line"])
    append_note(file_path, "Appended third line")
    read_summary(file_path)
