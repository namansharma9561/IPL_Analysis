from csv import DictReader
import matplotlib.pyplot as plt


DELIVERIES_FILE = "data/deliveries.csv"
OUTPUT_FILE = "plots/problem1.png"


def calculate():
    team_runs = {}

    with open(DELIVERIES_FILE, encoding="utf-8") as deliveries_file:
        deliveries_reader = DictReader(deliveries_file)

        for delivery in deliveries_reader:
            batting_team = delivery["batting_team"]
            total_runs = int(delivery["total_runs"])

            if batting_team not in team_runs:
                team_runs[batting_team] = 0

            team_runs[batting_team] += total_runs

    return team_runs


def plot(team_runs):
    teams = list(team_runs.keys())
    runs = list(team_runs.values())

    plt.figure(figsize=(12, 6))
    plt.bar(teams, runs)
    plt.xticks(rotation=45, ha="right")
    plt.title("Total Runs Scored by Each Team (IPL)")
    plt.xlabel("Teams")
    plt.ylabel("Runs")
    plt.tight_layout()
    plt.savefig(OUTPUT_FILE)
    plt.close()


def execute():
    team_runs = calculate()
    plot(team_runs)


if __name__ == "__main__":
    execute()
