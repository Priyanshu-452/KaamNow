
import os
import pandas as pd

# File Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

input_path = os.path.join(BASE_DIR, "workers_dataset.csv")
output_path = os.path.join(BASE_DIR, "workers_cleaned.csv")


# Load Dataset
df = pd.read_csv(input_path)

print("Original Dataset:")
print(df.head(10))


# 1. Clean Name
df["name"] = df["name"].str.strip().str.title()


# 2. Clean Skill
df["skill"] = df["skill"].str.strip().str.title()


# 3. Clean Location
df["location"] = df["location"].str.strip().str.title()


# 4. Convert Experience into Numeric
df["experience"] = (
    df["experience"]
    .astype(str)
    .str.extract(r"(\d+)", expand=False)
)

df["experience"] = pd.to_numeric(
    df["experience"],
    errors="coerce"
)


# 5. Convert Availability
df["available"] = df["available"].astype(bool)


# 6. Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())


# 7. Remove Duplicate Rows
df.drop_duplicates(inplace=True)


# 8. Save Clean Dataset
df.to_csv(output_path, index=False)


print("\nData Preprocessing Completed!")
print("Total Workers:", len(df))
print("Clean Dataset Location:", output_path)

print("\nCleaned Dataset:")
print(df)
