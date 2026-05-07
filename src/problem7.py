from csv import DictReader
import matplotlib.pyplot as plt


MATCHES_FILE = "data/matches.csv"
DELIVERIES_FILE = "data/deliveries.csv"
OUTPUT_FILE = "plots/problem7.png"


def get_2016_matches():
    match_ids = set()

    with open(MATCHES_FILE, encoding="utf-8") as matches_file:
        matches_reader = DictReader(matches_file)

        for match in matches_reader:
            if match["season"] == "2016":
                match_ids.add(match["id"])

    return match_ids


def calculate():
    match_ids = get_2016_matches()
    extra_runs = {}

    with open(DELIVERIES_FILE, encoding="utf-8") as deliveries_file:
        deliveries_reader = DictReader(deliveries_file)

        for delivery in deliveries_reader:
            if delivery["match_id"] in match_ids:
                team = delivery["bowling_team"]
                runs = int(delivery["extra_runs"])

                if team not in extra_runs:
                    extra_runs[team] = 0

                extra_runs[team] += runs

    return extra_runs


def plot(data):
    teams = list(data.keys())
    runs = list(data.values())

    plt.figure(figsize=(12, 6))
    plt.bar(teams, runs)
    plt.xticks(rotation=45, ha="right")
    plt.title("Extra Runs in 2016")
    plt.xlabel("Teams")
    plt.ylabel("Extra Runs")
    plt.tight_layout()
    plt.savefig(OUTPUT_FILE)
    plt.close()


def execute():
    plot(calculate())


if __name__ == "__main__":
    execute()
