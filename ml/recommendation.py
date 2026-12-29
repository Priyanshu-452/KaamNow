
import os
import pandas as pd


# File Path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

dataset_path = os.path.join(BASE_DIR, "workers_features.csv")


# Load Dataset
df = pd.read_csv(dataset_path)


def recommend_workers(skill, location, budget):

    workers = df.copy()

    # Filter Available Workers
    workers = workers[workers["available"] == True]

    # Match Skill
    workers = workers[
        workers["skill"].str.lower() == skill.lower()
    ]

    # Calculate Recommendation Score
    workers["score"] = 0

    # Location Match
    workers.loc[
        workers["location"].str.lower() == location.lower(),
        "score"
    ] += 40

    # Experience Score
    workers["score"] += workers["experience"].apply(
        lambda x: min(x * 2, 30)
    )

    # Budget Match
    workers.loc[
        workers["rate"] <= budget,
        "score"
    ] += 30

        # Sort by Highest Score and Lowest Rate
    workers = workers.sort_values(
        by=["score", "rate"],
        ascending=[False, True]
    )

    return workers

# Test Recommendation System
if __name__ == "__main__":

    skill = input("Enter Required Skill: ")
    location = input("Enter Location: ")
    budget = float(input("Enter Budget: "))

    result = recommend_workers(
        skill,
        location,
        budget
    )

    print("\nRecommended Workers:")

    if result.empty:
        print("No matching workers found!")

    else:
        print(
            result[
                [
                    "name",
                    "skill",
                    "experience",
                    "location",
                    "rate",
                    "score"
                ]
            ].to_string(index=False)
        )
