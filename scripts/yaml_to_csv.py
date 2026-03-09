import os
import yaml
import pandas as pd

input_folder = "data"
output_file = "data/csv_data/stock_data.csv"

records = []

for root, dirs, files in os.walk(input_folder):

    for file in files:

        if file.endswith(".yaml"):

            file_path = os.path.join(root, file)

            with open(file_path, "r") as f:

                data = yaml.safe_load(f)

                if isinstance(data, list):

                    for item in data:

                        record = {
                            "symbol": item.get("Ticker"),
                            "open": item.get("open"),
                            "high": item.get("high"),
                            "low": item.get("low"),
                            "close": item.get("close"),
                            "volume": item.get("volume"),
                            "date": item.get("date")
                        }

                        records.append(record)

df = pd.DataFrame(records)

os.makedirs("data/csv_data", exist_ok=True)

df.to_csv(output_file, index=False)

print("CSV created successfully")
print("Total rows:", len(df))