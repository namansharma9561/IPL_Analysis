from csv import DictReader
import matplotlib.pyplot as plt


MATCHES_FILE = "data/matches.csv"
DELIVERIES_FILE = "data/deliveries.csv"
OUTPUT_FILE = "plots/problem8.png"


def get_2015_matches():
    match_ids = set()

    with open(MATCHES_FILE, encoding="utf-8") as matches_file:
        matches_reader = DictReader(matches_file)

        for match in matches_reader:
            if match["season"] == "2015":
                match_ids.add(match["id"])

    return match_ids


def calculate():
    match_ids = get_2015_matches()
    bowler_runs = {}
    bowler_balls = {}

    with open(DELIVERIES_FILE, encoding="utf-8") as deliveries_file:
        deliveries_reader = DictReader(deliveries_file)

        for delivery in deliveries_reader:
            if delivery["match_id"] in match_ids:
                bowler = delivery["bowler"]
                runs = int(delivery["total_runs"])

                if bowler not in bowler_runs:
                    bowler_runs[bowler] = 0
                    bowler_balls[bowler] = 0

                bowler_runs[bowler] += runs
                bowler_balls[bowler] += 1

    economy = {}

    for bowler in bowler_runs:
        overs = bowler_balls[bowler] / 6
        economy[bowler] = bowler_runs[bowler] / overs

    sorted_bowlers = sorted(economy.items(), key=lambda x: x[1])
    return dict(sorted_bowlers[:10])


def plot(data):
    bowlers = list(data.keys())
    economy = list(data.values())

    plt.figure(figsize=(12, 6))
    plt.bar(bowlers, economy)
    plt.xticks(rotation=45, ha="right")
    plt.title("Top 10 Economical Bowlers (2015)")
    plt.xlabel("Bowlers")
    plt.ylabel("Economy")
    plt.tight_layout()
    plt.savefig(OUTPUT_FILE)
    plt.close()


def execute():
    plot(calculate())


if __name__ == "__main__":
    execute()
