


import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    transaction_summary = {}

    total_transactions = 0
    total_fraud = 0

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)
        headers = next(reader)

        type_index = headers.index("type")
        fraud_index = headers.index("isFraud")

        for row in reader:

            transaction_type = row[type_index]
            is_fraud = row[fraud_index]

            if transaction_type not in transaction_summary:

                transaction_summary[transaction_type] = {
                    "total": 0,
                    "fraud": 0
                }

            transaction_summary[transaction_type]["total"] += 1

            total_transactions += 1

            if is_fraud == "1":

                transaction_summary[transaction_type]["fraud"] += 1
                total_fraud += 1

    print("\n========== TRANSACTION VOLUME ANALYSIS ==========")

    for transaction_type, data in transaction_summary.items():

        volume_percentage = (
            data["total"] / total_transactions
        ) * 100

        fraud_contribution = (
            data["fraud"] / total_fraud
        ) * 100

        print("\nTransaction Type:", transaction_type)

        print("Total Transactions:", data["total"])

        print("Transaction Volume Percentage:", round(volume_percentage, 2), "%")

        print("Fraud Transactions:", data["fraud"])

        print("Contribution to Total Fraud:", round(fraud_contribution, 2), "%")

    print("\nTotal Transactions:", total_transactions)
    print("Total Fraud Transactions:", total_fraud)

    print("\nAnalysis completed successfully!")

else:

    print("Dataset not found!")
