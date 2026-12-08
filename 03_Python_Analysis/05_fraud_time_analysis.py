


import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    time_summary = {}

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)
        headers = next(reader)

        step_index = headers.index("step")
        amount_index = headers.index("amount")
        fraud_index = headers.index("isFraud")

        for row in reader:

            step = int(row[step_index])
            amount = float(row[amount_index])
            is_fraud = row[fraud_index]

            if step not in time_summary:

                time_summary[step] = {
                    "total": 0,
                    "fraud": 0,
                    "fraud_amount": 0
                }

            time_summary[step]["total"] += 1

            if is_fraud == "1":

                time_summary[step]["fraud"] += 1
                time_summary[step]["fraud_amount"] += amount

    highest_fraud_step = 0
    highest_fraud_count = 0

    total_fraud = 0

    print("\n========== FRAUD BY TIME STEP ==========")

    for step, data in sorted(time_summary.items()):

        total_fraud += data["fraud"]

        if data["fraud"] > highest_fraud_count:

            highest_fraud_count = data["fraud"]
            highest_fraud_step = step

    print("Total Time Steps:", len(time_summary))

    print("Total Fraud Transactions:", total_fraud)

    print("Time Step With Highest Fraud:", highest_fraud_step)

    print("Highest Fraud Transactions:", highest_fraud_count)

    print("\n========== TOP 10 FRAUD TIME STEPS ==========")

    sorted_steps = sorted(
        time_summary.items(),
        key=lambda item: item[1]["fraud"],
        reverse=True
    )

    for step, data in sorted_steps[:10]:

        print("\nTime Step:", step)
        print("Total Transactions:", data["total"])
        print("Fraud Transactions:", data["fraud"])
        print("Fraud Amount:", round(data["fraud_amount"], 2))

    print("\nAnalysis completed successfully!")

else:

    print("Dataset not found!")
