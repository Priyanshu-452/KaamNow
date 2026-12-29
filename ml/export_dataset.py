
import os
import sys
import django
import pandas as pd

# Add Project Root Path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

# Django Setup
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "kaamnow_backend.settings"
)

django.setup()

from main.models import Worker


# Fetch Workers from MySQL Database
workers = Worker.objects.select_related("user").all()

data = []

for worker in workers:
    data.append({
        "name": worker.user.fullname,
        "skill": worker.skill,
        "experience": worker.experience,
        "location": worker.location,
        "rate": float(worker.rate),
        "available": worker.available
    })


# Convert Data into DataFrame
df = pd.DataFrame(data)


# Save Dataset
dataset_path = os.path.join(
    os.path.dirname(__file__),
    "workers_dataset.csv"
)

df.to_csv(dataset_path, index=False)


print("ML Dataset Created Successfully!")
print("Total Workers:", len(df))
print("Dataset Location:", dataset_path)

print("\nDataset Preview:")
print(df.head(10))
