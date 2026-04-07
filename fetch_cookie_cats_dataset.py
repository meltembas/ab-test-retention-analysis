import pandas as pd
import urllib.request

def fetch_data():
    print("Downloading the famous 'Cookie Cats' A/B Testing Dataset...")
    url = "https://raw.githubusercontent.com/ryanschaub/Mobile-Games-A-B-Testing-with-Cookie-Cats/master/cookie_cats.csv"
    try:
        df = pd.read_csv(url)
        df.to_csv("ab_test_data.csv", index=False)
        print(f"Success! Downloaded {len(df)} rows of real player telemetry.")
        print("\nDataset Snapshot:")
        print(df.head())
    except Exception as e:
        print("Failed to download dataset. Error:", e)

if __name__ == "__main__":
    fetch_data()
