# The goldfish, Sprint, now attends standup and owns the roadmap.
import os

TEXT = (
    "Sorry I'm two hours late - the elevator stopped between floors, and "
    "by the time security freed us I'd taught six strangers our Q3 roadmap "
    "and adopted a goldfish."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
