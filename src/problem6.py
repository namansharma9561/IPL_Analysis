from csv import DictReader
import matplotlib.pyplot as plt


MATCHES_FILE = "data/matches.csv"
OUTPUT_FILE = "plots/problem6.png"


def calculate():
    season_wins = {}

    with open(MATCHES_FILE, encoding="utf-8") as matches_file:
        matches_reader = DictReader(matches_file)

        for match in matches_reader:
            season = match["season"]
            winner = match["winner"]

            if winner:
                if season not in season_wins:
                    season_wins[season] = {}

                if winner not in season_wins[season]:
                    season_wins[season][winner] = 0

                season_wins[season][winner] += 1

    return season_wins


def plot(data):
    seasons = sorted(data.keys())
    teams = set()

    for season in data:
        teams.update(data[season].keys())

    teams = list(teams)
    bottom = [0] * len(seasons)

    plt.figure(figsize=(12, 6))

    for team in teams:
        values = [data[season].get(team, 0) for season in seasons]
        plt.bar(seasons, values, bottom=bottom, label=team)
        bottom = [i + j for i, j in zip(bottom, values)]

    plt.title("Matches Won per Team per Year")
    plt.xlabel("Season")
    plt.ylabel("Wins")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_FILE)
    plt.close()


def execute():
    plot(calculate())


if __name__ == "__main__":
    execute()
