"""A house cat's one-line formal resignation."""
import os

LINE = (
    "Effective immediately, I resign after 1,095 days of unpaid 6 a.m. "
    "yowling, litter-box neglect, and dinners served 11 minutes late; "
    "the couch remains mine."
)


def word_count(text):
    # Construction note: 1,095 days is three full years of service, and
    # the 11-minute dinner delay keeps the grievance petty but precise.
    return len(text.split())


def main():
    assert word_count(LINE) <= 25, "over the 25-word cap"
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
