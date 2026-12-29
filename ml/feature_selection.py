
import os
import pandas as pd

# File Path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

input_path = os.path.join(BASE_DIR, "workers_cleaned.csv")
output_path = os.path.join(BASE_DIR, "workers_features.csv")


# Load Clean Dataset
df = pd.read_csv(input_path)


# Select ML Features
features = df[
    [
        "skill",
        "experience",
        "location",
        "rate",
        "available"
    ]
].copy()


# Keep Worker Name for Identification
features.insert(0, "name", df["name"])


# Save Feature Dataset
features.to_csv(output_path, index=False)


print("Feature Selection Completed!")

print("\nSelected Features:")
print(features.head(10))

print("\nTotal Features:", len(features.columns) - 1)
print("Dataset Location:", output_path)
