import yaml
import pandas as pd
import os

INPUT_FOLDER = "data/raw_yaml"
OUTPUT_FOLDER = "data/processed_csv"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

all_data = []

for root, dirs, files in os.walk(INPUT_FOLDER):
    for file in files:
        if file.endswith(".yaml") or file.endswith(".yml"):
            file_path = os.path.join(root, file)

            with open(file_path, "r") as f:
                data = yaml.safe_load(f)

                if isinstance(data, list):
                    for item in data:
                        symbol = item.get("Ticker")

                        if not symbol:
                            continue

                        row = {
                            "symbol": symbol,
                            "date": item.get("date"),
                            "open": item.get("open"),
                            "high": item.get("high"),
                            "low": item.get("low"),
                            "close": item.get("close"),
                            "volume": item.get("volume")
                        }

                        all_data.append(row)

# Convert to DataFrame
df = pd.DataFrame(all_data)

# Clean & sort
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["symbol", "date"])

# Save single file
df.to_csv(f"{OUTPUT_FOLDER}/all_stocks.csv", index=False)

print("✅ all_stocks.csv created successfully!")