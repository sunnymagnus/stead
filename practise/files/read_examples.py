def read_single_line(file_path: str = "data.txt") -> str:
    """Reads only the first line of the file."""
    with open(file_path, "r", encoding="utf_8") as file:
        line = file.readline()
    return line


def read_multiple_lines(file_path: str = "data.txt") -> list[str]:
    """Reads all lines of the file as a list."""
    with open(file_path, "r", encoding="utf_8") as file:
        lines = file.readlines()
    return lines


def read_complete_file(file_path: str = "data.txt") -> str:
    """Reads the entire file as a single string."""
    with open(file_path, "r", encoding="utf_8") as file:
        context = file.read()
    return context


def main():
    print(read_single_line())
    print(read_multiple_lines())
    print(read_complete_file())


if __name__ == "__main__":
    main()
