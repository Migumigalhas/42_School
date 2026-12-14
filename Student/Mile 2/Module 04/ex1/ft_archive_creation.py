import sys
import typing


def transform(content: str) -> str:
    lines: list = content.split("\n")
    if len(lines) > 0 and lines[len(lines) - 1] == "":
        lines.pop()
    result: str = ""
    for line in lines:
        result += line + "#\n"
    return result


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    path: str = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{path}'")

    f: typing.IO | None = None
    try:
        f = open(path, "r")
        content: str = f.read()
        f.close()
    except Exception as e:
        print(f"Error opening file '{path}': {e}")
        if f is not None:
            f.close()
        return

    print("---\n")
    print(content)
    print("\n---")
    print(f"File '{path}' closed.")

    print("\nTransform data:")
    new_content: str = transform(content)
    print("---\n")
    print(new_content, end="")
    print("\n---")

    try:
        out_name: str = input("Enter new file name (or empty): ")
    except EOFError:
        out_name = ""
        print()

    if len(out_name) == 0:
        print("Not saving data.")
        return

    print(f"Saving data to '{out_name}'")
    out: typing.IO | None = None
    try:
        out = open(out_name, "w")
        out.write(new_content)
        out.close()
        print(f"Data saved in file '{out_name}'.")
    except Exception as e:
        print(f"Error saving file '{out_name}': {e}")
        if out is not None:
            out.close()


if __name__ == "__main__":
    main()
