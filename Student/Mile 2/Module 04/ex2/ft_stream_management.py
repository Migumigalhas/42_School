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
        print("Usage: ft_stream_management.py <file>")
        return

    path: str = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{path}'")

    f: typing.IO | None = None
    try:
        f = open(path, "r")
        content: str = f.read()
    except Exception as e:
        print(f"[STDERR] Error opening file '{path}': {e}", file=sys.stderr)
        if f is not None:
            f.close()
        return

    print("---\n")
    print(content)
    print("\n---")
    f.close()
    print(f"File '{path}' closed.")

    print("\nTransform data:")
    new_content: str = transform(content)
    print("---\n")
    print(new_content)
    print("\n---")

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    out_name: str = sys.stdin.readline()
    if len(out_name) == 0:
        print()
    out_name = out_name.rstrip("\r\n")

    if len(out_name) == 0:
        print("Not saving data.")
        return

    print(f"Saving data to '{out_name}'")
    out: typing.IO | None = None
    try:
        out = open(out_name, "w")
        out.write(new_content)
        out.close()
    except Exception as e:
        print(f"[STDERR] Error opening file '{out_name}': {e}",
              file=sys.stderr)
        if out is not None:
            out.close()
        return
    print(f"Data saved in file '{out_name}'.")


if __name__ == "__main__":
    main()
