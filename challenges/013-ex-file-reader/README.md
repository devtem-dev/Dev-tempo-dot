# 013 EXTRA — File Reader

A small Python program that opens a text file and prints its contents in the terminal.

## Requirements

- Python 3.8 or newer
- No third-party packages

## Run the program

From the repository root:

```bash
python challenges/013-ex-file-reader/main.py
```

Or from this directory:

```bash
cd challenges/013-ex-file-reader
python main.py
```

## Files

- `main.py` — reads the sample file and prints its contents.
- `sample.txt` — sample text containing multiple lines.

## How it works

- `Path(__file__).parent` locates the directory containing the script.
- `open(path, "r", encoding="utf-8")` opens the file for reading as UTF-8 text.
- `file.read()` reads the complete contents of the file.
- `with` ensures that the file is closed when reading is finished, even if an error occurs.
- The exception handlers report a missing file, denied permission, or another operating-system error.

To test the missing-file handler, temporarily rename `sample.txt`, run the program, and then restore the original filename.
