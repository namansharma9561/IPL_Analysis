from csv import DictReader
import matplotlib.pyplot as plt


MATCHES_FILE = "data/matches.csv"
OUTPUT_FILE = "plots/problem5.png"


def calculate():
    matches_per_season = {}

    with open(MATCHES_FILE, encoding="utf-8") as matches_file:
        matches_reader = DictReader(matches_file)

        for match in matches_reader:
            season = match["season"]

            if season not in matches_per_season:
                matches_per_season[season] = 0

            matches_per_season[season] += 1

    return matches_per_season


def plot(data):
    seasons = list(data.keys())
    matches = list(data.values())

    plt.figure(figsize=(12, 6))
    plt.bar(seasons, matches)

    plt.title("Matches Played Per Year")
    plt.xlabel("Season")
    plt.ylabel("Matches")

    plt.tight_layout()
    plt.savefig(OUTPUT_FILE)
    plt.close()


def execute():
    plot(calculate())


if __name__ == "__main__":
    execute()
