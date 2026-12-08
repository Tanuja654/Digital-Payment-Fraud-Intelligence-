


import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    fraud_by_type_time = {}

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)
        headers = next(reader)

        step_index = headers.index("step")
        type_index = headers.index("type")
        fraud_index = headers.index("isFraud")

        for row in reader:

            step = row[step_index]
            transaction_type = row[type_index]
            is_fraud = row[fraud_index]

            if is_fraud == "1":

                key = (step, transaction_type)

                if key not in fraud_by_type_time:
                    fraud_by_type_time[key] = 0

                fraud_by_type_time[key] += 1

    print("\n========== FRAUD BY TRANSACTION TYPE AND TIME ==========")

    sorted_results = sorted(
        fraud_by_type_time.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("\nTop 10 Fraud Type-Time Combinations:\n")

    for key, count in sorted_results[:10]:

        step, transaction_type = key

        print("Time Step:", step)
        print("Transaction Type:", transaction_type)
        print("Fraud Transactions:", count)
        print("--------------------------------")

    print("\nTotal Fraud Transactions:", sum(fraud_by_type_time.values()))

    print("\nAnalysis completed successfully!")

else:
    print("Dataset not found!")
