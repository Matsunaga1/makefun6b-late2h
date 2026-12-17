# The parrot has since been promoted to navigator. Send help.
import os

TEXT = (
    "Sorry I'm two hours late — my neighbor's parrot escaped into my car, "
    "learned my GPS voice, and rerouted me to three pet stores before I noticed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
