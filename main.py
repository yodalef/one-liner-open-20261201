LINE = "I don't have a bad memory; I have a highly selective archive with an aggressive deletion policy."


def validated_line() -> str:
    line = LINE.strip()
    assert 1 <= len(line) <= 280, f"entry must be 1-280 characters, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    return line


def main() -> None:
    import os
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validated_line() + "\n")
    print(validated_line())


if __name__ == "__main__":
    main()
