"""Entry for make.fun: Your Wallet's One-Line Yelp Review of Your Spending."""

LINE = (
    "2 stars. Owner treats me like a suggestion: $14 bubble tea daily, a gym "
    "membership untouched since March, then asks where it all went. "
    "I was there for every tap. I know."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
