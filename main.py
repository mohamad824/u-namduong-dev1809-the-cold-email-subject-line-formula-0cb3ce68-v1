TEXT = (
    "Formula: [Name], your [specific leak] is costing ~[amount]/mo — fix in [time]? "
    "Example: Maya, your abandoned carts cost ~$4,200/mo — fix in 9 minutes?"
)


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
