from __future__ import annotations

from pathlib import Path
from typing import Callable


def add_line_numbers(original_text: str) -> str:
    """
    Return a modified version of the text where each line is prefixed with a
    zero-padded line number and a colon, preserving original line endings.
    Example:
        0001: First line\n
        0002: Second line\n
    """
    numbered_lines: list[str] = []
    for line_index, line in enumerate(original_text.splitlines(keepends=True), start=1):
        numbered_lines.append(f"{line_index:04d}: {line}")
    return "".join(numbered_lines)


def compute_output_path(input_path: Path) -> Path:
    """
    Compute an output path in the same directory as input_path, inserting
    "_modified" before the file extension (if any). If there is no suffix,
    simply append "_modified" to the filename.
    """
    if input_path.suffix:
        return input_path.with_name(f"{input_path.stem}_modified{input_path.suffix}")
    return input_path.with_name(f"{input_path.name}_modified")


def read_text_file(path: Path, encoding: str = "utf-8") -> str:
    """Read and return the entire contents of a text file using the given encoding."""
    with path.open("r", encoding=encoding) as file_handle:
        return file_handle.read()


def write_text_file(path: Path, content: str, encoding: str = "utf-8") -> None:
    """Write the given content to a text file using the given encoding."""
    with path.open("w", encoding=encoding, newline="") as file_handle:
        file_handle.write(content)


def transform_file(
    input_path: Path,
    transform: Callable[[str], str] = add_line_numbers,
    *,
    input_encoding: str = "utf-8",
    output_encoding: str = "utf-8",
) -> Path:
    """
    Read a file at input_path, transform its contents, and write to a new file.

    Returns the output path on success.
    """
    original_text: str = read_text_file(input_path, encoding=input_encoding)
    modified_text: str = transform(original_text)

    output_path: Path = compute_output_path(input_path)
    write_text_file(output_path, modified_text, encoding=output_encoding)
    return output_path


def main() -> None:
    print("File Read & Write Challenge: add line numbers to a text file.")
    user_input: str = input("Enter the path to the input file: ").strip().strip('"')

    input_path = Path(user_input)
    if not user_input:
        print("Error: No filename provided.")
        return

    try:
        output_path = transform_file(input_path)
    except FileNotFoundError:
        print(f"Error: File not found -> {input_path}")
        return
    except IsADirectoryError:
        print(f"Error: The path is a directory, not a file -> {input_path}")
        return
    except PermissionError:
        print(f"Error: Permission denied when reading -> {input_path}")
        return
    except UnicodeDecodeError as error:
        print(
            "Error: Could not decode file using UTF-8. "
            "Try saving the file with UTF-8 encoding or adjust the script to use the correct encoding."
        )
        print(f"Details: {error}")
        return
    except OSError as error:
        print(f"I/O Error while reading or writing files: {error}")
        return

    print(f"Success: Wrote modified file to -> {output_path}")


if __name__ == "__main__":
    main()


