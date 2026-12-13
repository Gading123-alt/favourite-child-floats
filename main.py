import os

ENTRY = (
    "After my 'exceeds expectations' review, my raise was 0.00% because "
    "'the budget is a family,' yet your new boat is named Q3—"
    "congratulations, the family has a favourite child, and it floats."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write((ENTRY + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
