from csv import DictReader
import matplotlib.pyplot as plt


DELIVERIES_FILE = "data/deliveries.csv"
OUTPUT_FILE = "plots/problem2.png"
RCB = "Royal Challengers Bangalore"


def calculate():
    batsman_runs = {}

    with open(DELIVERIES_FILE, encoding="utf-8") as deliveries_file:
        deliveries_reader = DictReader(deliveries_file)

        for delivery in deliveries_reader:
            if delivery["batting_team"] == RCB:
                batsman = delivery["batsman"]
                runs = int(delivery["batsman_runs"])

                if batsman not in batsman_runs:
                    batsman_runs[batsman] = 0

                batsman_runs[batsman] += runs

    sorted_batsmen = sorted(
        batsman_runs.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    return dict(sorted_batsmen[:10])


def plot(data):
    batsmen = list(data.keys())
    runs = list(data.values())

    plt.figure(figsize=(12, 6))
    plt.bar(batsmen, runs)
    plt.xticks(rotation=45, ha="right")
    plt.title("Top 10 RCB Batsmen")
    plt.xlabel("Batsmen")
    plt.ylabel("Runs")
    plt.tight_layout()
    plt.savefig(OUTPUT_FILE)
    plt.close()


def execute():
    plot(calculate())


if __name__ == "__main__":
    execute()
