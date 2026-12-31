from pathlib import Path


def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            contents = file.read()
            print(contents)

    except FileNotFoundError:
        print(f"Error: File not found: {path}")

    except PermissionError:
        print(f"Error: Permission denied: {path}")

    except OSError as error:
        print(f"Error reading file: {error}")


def main():
    file_path = Path(__file__).parent / "sample.txt"
    read_file(file_path)


if __name__ == "__main__":
    main()
