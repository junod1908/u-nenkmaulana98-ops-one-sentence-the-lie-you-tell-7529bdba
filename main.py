"""The Coffee Ring Knows: write the one-line entry to /output/entry.txt."""
# The Coffee Ring Knows — audited pick, see README.
import os

LINE = "I tell myself I'll wash yesterday's mug before I leave, a lie the dried coffee ring has heard every morning this week."
LIMIT = 240


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
