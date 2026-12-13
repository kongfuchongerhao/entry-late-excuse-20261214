"""One-line excuse for being late."""

EXCUSE = "My alarm clock filed for divorce."


def main() -> None:
    print(EXCUSE)
    with open("entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
