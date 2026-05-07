from csv import DictReader
import matplotlib.pyplot as plt


MATCHES_FILE = "data/matches.csv"
OUTPUT_FILE = "plots/problem4.png"


def calculate():
    season_team = {}

    with open(MATCHES_FILE, encoding="utf-8") as matches_file:
        matches_reader = DictReader(matches_file)

        for match in matches_reader:
            season = match["season"]
            team1 = match["team1"]
            team2 = match["team2"]

            if season not in season_team:
                season_team[season] = {}

            for team in [team1, team2]:
                if team not in season_team[season]:
                    season_team[season][team] = 0

                season_team[season][team] += 1

    return season_team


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

    plt.xticks(rotation=45)
    plt.title("Matches Played by Team per Season")
    plt.xlabel("Season")
    plt.ylabel("Matches")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_FILE)
    plt.close()


def execute():
    plot(calculate())


if __name__ == "__main__":
    execute()
