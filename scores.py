
import matplotlib.pyplot as plt
import pandas as pd
import requests

API_URL = "https://assignment-mock-api.avijusanjai.workers.dev/scores"


def fetch_scores():
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()
    return pd.DataFrame(response.json(), columns=["name", "score"])


def clean_scores(df):
    # to_numeric turns true/false into 1/0, so blank those first
    scores = df["score"].map(lambda s: s if type(s) in (int, float, str) else None)
    df["score"] = pd.to_numeric(scores, errors="coerce")
    return df[df["score"].between(0, 100)]


def plot_scores(df, average):
    plt.rcParams["text.parse_math"] = False  # so a $ in a name isn't read as math
    plt.figure(figsize=(10, 5))
    # numbered bars, so two students with the same name get one bar each
    plt.bar(range(len(df)), df["score"], tick_label=df["name"])
    plt.axhline(average, label=f"Average: {average:.2f}")
    plt.title("Student test scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.legend()
    plt.show()


def main():
    try:
        df = fetch_scores()
    except (requests.RequestException, ValueError, TypeError) as error:
        print("Could not fetch scores:", error)
        return

    total = len(df)
    df = clean_scores(df)
    print(f"Left out {total - len(df)} of {total} rows with an invalid score")
    if df.empty:
        print("No valid scores found")
        return

    average = df["score"].mean()
    print(f"Average score: {average:.2f}")
    plot_scores(df, average)


if __name__ == "__main__":
    main()
