from csv import DictReader
import matplotlib.pyplot as plt


MATCHES_FILE = "data/matches.csv"
OUTPUT_FILE = "plots/problem3.png"

UMP_COUNTRY = {
    "Aleem Dar": "Pakistan",
    "Asad Rauf": "Pakistan",
    "Simon Taufel": "Australia",
    "Steve Davis": "Australia",
    "Bruce Oxenford": "Australia",
    "Billy Bowden": "New Zealand",
    "Richard Illingworth": "England",
    "Nigel Llong": "England",
    "Paul Reiffel": "Australia",
    "Rod Tucker": "Australia",
    "Ian Gould": "England",
    "Marais Erasmus": "South Africa",
    "Kumar Dharmasena": "Sri Lanka",
    "Chris Gaffaney": "New Zealand",
}


def calculate():
    country_count = {}
    with open(MATCHES_FILE, encoding="utf-8") as matches_file:
        matches_reader = DictReader(matches_file)

        for match in matches_reader:
            for umpire_column in ["umpire1", "umpire2"]:
                umpire = match[umpire_column]

                if umpire in UMP_COUNTRY:
                    country = UMP_COUNTRY[umpire]

                    if country not in country_count:
                        country_count[country] = 0

                    country_count[country] += 1

    return country_count


def plot(data):
    countries = list(data.keys())
    umpire_counts = list(data.values())

    plt.figure(figsize=(10, 5))
    plt.bar(countries, umpire_counts)

    plt.title("Foreign Umpires by Country")
    plt.xlabel("Country")
    plt.ylabel("Number of Umpires")

    plt.tight_layout()
    plt.savefig(OUTPUT_FILE)
    plt.close()


def execute():
    plot(calculate())


if __name__ == "__main__":
    execute()
