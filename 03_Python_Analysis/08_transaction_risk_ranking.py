


import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    transaction_summary = {}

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

            if is_fraud == "1":

                transaction_summary[transaction_type]["fraud"] += 1

    risk_ranking = []

    for transaction_type, data in transaction_summary.items():

        fraud_rate = (data["fraud"] / data["total"]) * 100

        risk_ranking.append({
            "type": transaction_type,
            "total": data["total"],
            "fraud": data["fraud"],
            "fraud_rate": fraud_rate
        })

    risk_ranking.sort(
        key=lambda item: item["fraud_rate"],
        reverse=True
    )

    print("\n========== TRANSACTION FRAUD RISK RANKING ==========")

    rank = 1

    for data in risk_ranking:

        print("\nRank:", rank)
        print("Transaction Type:", data["type"])
        print("Total Transactions:", data["total"])
        print("Fraud Transactions:", data["fraud"])
        print("Fraud Rate:", round(data["fraud_rate"], 4), "%")

        rank += 1

    print("\nAnalysis completed successfully!")

else:

    print("Dataset not found!")
