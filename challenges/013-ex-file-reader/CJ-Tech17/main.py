#!/usr/bin/env python3
"""READR — A smart, lightweight terminal file reader."""

from pathlib import Path
import argparse
import sys


ROOT = Path(__file__).resolve().parent


def read_file(filename: str) -> bool:
    """Read and display a UTF-8 text file safely."""

    try:
        target = (ROOT / filename).resolve()

        # Keep file access inside this project directory.
        if not target.is_relative_to(ROOT):
            print("\n[ERROR] Access outside the project directory is not allowed.")
            return False

        if not target.exists():
            print(f"\n[ERROR] File not found: {filename}")
            return False

        if not target.is_file():
            print(f"\n[ERROR] Not a regular file: {filename}")
            return False

        content = target.read_text(encoding="utf-8")
        lines = content.splitlines()

        print("\n" + "=" * 58)
        print(f"  FILE: {target.name}")
        print("=" * 58)

        if not content:
            print("\n  [This file is empty.]")
        else:
            for number, line in enumerate(lines, start=1):
                print(f"  {number:>4} | {line}")

        words = len(content.split())
        characters = len(content)
        size = target.stat().st_size

        print("\n" + "-" * 58)
        print("  FILE STATISTICS")
        print("-" * 58)
        print(f"  Lines:       {len(lines)}")
        print(f"  Words:       {words}")
        print(f"  Characters:  {characters}")
        print(f"  Size:        {size:,} bytes")
        print("=" * 58)

        return True

    except FileNotFoundError:
        print(f"\n[ERROR] File not found: {filename}")
    except PermissionError:
        print(f"\n[ERROR] Permission denied: {filename}")
    except UnicodeDecodeError:
        print(f"\n[ERROR] The file is not valid UTF-8 text: {filename}")
    except IsADirectoryError:
        print(f"\n[ERROR] The selected path is a directory: {filename}")
    except OSError as error:
        print(f"\n[ERROR] Could not read file: {error}")

    return False


def main() -> int:
    parser = argparse.ArgumentParser(
        description="READR — Read and inspect text files from your project directory."
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Relative path to the text file (defaults to sample.txt).",
    )
    args = parser.parse_args()

    print("\n" + "=" * 58)
    print("  READR | SMART TERMINAL FILE READER")
    print("=" * 58)

    filename = args.file

    if filename is None:
        filename = input("\n  Enter filename [sample.txt]: ").strip()
        filename = filename or "sample.txt"

    return 0 if read_file(filename) else 1


if __name__ == "__main__":
    sys.exit(main())
