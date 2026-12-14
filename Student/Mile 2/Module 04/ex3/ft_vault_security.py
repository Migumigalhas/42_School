def secure_archive(file_name: str, action: str = "read",
                   content: str = "") -> tuple[bool, str]:
    """Safely read from or write to a file.

    Returns (True, file contents) or (True, success message) on success,
    and (False, error message) on failure.
    """
    if action == "read":
        try:
            with open(file_name, "r") as f:
                return (True, f.read())
        except Exception as e:
            return (False, str(e))
    elif action == "write":
        try:
            with open(file_name, "w") as f:
                f.write(content)
            return (True, "Content successfully written to file")
        except Exception as e:
            return (False, str(e))
    return (False, f"Invalid action '{action}': use 'read' or 'write'")


def main() -> None:
    print("=== Cyber Archives Security ===\n")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print()

    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))
    print()

    print("Using 'secure_archive' to read from a regular file:")
    result: tuple[bool, str] = secure_archive("ancient_fragment.txt")
    print(result)
    print()

    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("new_fragment.txt", "write", result[1]))


if __name__ == "__main__":
    main()
