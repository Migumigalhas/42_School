import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    path: str = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{path}'")

    f: typing.IO | None = None
    try:
        f = open(path, "r")
        content: str = f.read()
    except Exception as e:
        print(f"Error opening file '{path}': {e}")
        if f is not None:
            f.close()
        return

    print("---")
    print()
    print(content)
    print()
    print("---")
    f.close()
    print(f"File '{path}' closed.")


if __name__ == "__main__":
    main()
