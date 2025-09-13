import pandas as pd
import numpy as np

# Load your existing dataset (adjust the path to where your CSV is saved)
df = pd.read_csv("C:/Nemsutalks/data/Updated_Datasetprojpowerbi.csv")

# Define date range (2023-01-01 to 2024-12-31)
start_date = pd.to_datetime("2023-01-01")
end_date = pd.to_datetime("2024-12-31")

# Find rows where Resolved == "Date"
mask = df["Resolved"] == "Date"
count = mask.sum()

# Generate random dates for those rows
random_dates = pd.to_datetime(
    np.random.randint(start_date.value // 10**9,
                      end_date.value // 10**9,
                      count),
    unit="s"
)

# Replace "Date" with random real dates
df.loc[mask, "Resolved"] = random_dates.strftime("%Y-%m-%d")

# Save as new CSV
df.to_csv("Updated_Datasetprojpowerbi_realDates.csv", index=False)

print("✅ File saved as Updated_Datasetprojpowerbi_realDates.csv")
