import os

LINE = (
    "Sorry I'm late: my overnight refactor deprecated the deadline itself, "
    "migrated us to Deadline v2, and helpfully deleted yesterday's due date "
    "as legacy code."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
