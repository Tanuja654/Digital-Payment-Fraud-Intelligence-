



import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    transaction_summary = {}

    total_fraud = 0
    total_flagged = 0
    flagged_and_fraud = 0
    fraud_not_flagged = 0

    total_fraud_amount = 0

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)
        headers = next(reader)

        # Find column positions
        type_index = headers.index("type")
        amount_index = headers.index("amount")
        fraud_index = headers.index("isFraud")
        flagged_index = headers.index("isFlaggedFraud")

        # Read transactions
        for row in reader:

            transaction_type = row[type_index]
            amount = float(row[amount_index])

            is_fraud = row[fraud_index]
            is_flagged = row[flagged_index]

            # Create dictionary for each transaction type
            if transaction_type not in transaction_summary:

                transaction_summary[transaction_type] = {
                    "total": 0,
                    "fraud": 0,
                    "legitimate": 0,
                    "fraud_amount": 0
                }

            # Count total transactions
            transaction_summary[transaction_type]["total"] += 1

            # Count fraudulent transactions
            if is_fraud == "1":

                transaction_summary[transaction_type]["fraud"] += 1

                transaction_summary[transaction_type]["fraud_amount"] += amount

                total_fraud += 1
                total_fraud_amount += amount

            else:

                transaction_summary[transaction_type]["legitimate"] += 1

            # Check existing system flags
            if is_flagged == "1":

                total_flagged += 1

                if is_fraud == "1":
                    flagged_and_fraud += 1

                else:
                    fraud_not_flagged += 0

            # Count fraud not flagged by existing system
            if is_fraud == "1" and is_flagged == "0":
                fraud_not_flagged += 1

    # Display transaction analysis
    print("\n========== FRAUD BY TRANSACTION TYPE ==========")

    for transaction_type, data in transaction_summary.items():

        fraud_percentage = (
            data["fraud"] / data["total"]
        ) * 100

        print("\nTransaction Type:", transaction_type)
        print("Total Transactions:", data["total"])
        print("Fraud Transactions:", data["fraud"])
        print("Legitimate Transactions:", data["legitimate"])
        print("Fraud Percentage:", round(fraud_percentage, 4), "%")
        print("Total Fraud Amount:", round(data["fraud_amount"], 2))

    # Display overall system analysis
    print("\n========== EXISTING SYSTEM PERFORMANCE ==========")

    print("Total Fraudulent Transactions:", total_fraud)
    print("Total Flagged Transactions:", total_flagged)
    print("Flagged Fraud Transactions:", flagged_and_fraud)
    print("Fraud Not Flagged:", fraud_not_flagged)

    detection_rate = (flagged_and_fraud / total_fraud) * 100

    print("Fraud Detection Rate:", round(detection_rate, 4), "%")

    print("\nTotal Fraud Amount:", round(total_fraud_amount, 2))

    print("\nAnalysis completed successfully!")

else:

    print("Dataset not found!")
