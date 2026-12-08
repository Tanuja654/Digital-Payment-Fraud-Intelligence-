

import csv
import os

# Dataset path
file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    # Initialize counters
    total_transactions = 0
    fraud_count = 0
    legitimate_count = 0
    flagged_count = 0

    # Count transaction types
    transaction_types = {}

    # Count missing values
    missing_values = {}

    # Count records with incorrect column counts
    incorrect_records = 0

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)

        # Read column names
        headers = next(reader)

        # Initialize missing value counters
        for column in headers:
            missing_values[column] = 0

        # Get column positions
        type_index = headers.index("type")
        fraud_index = headers.index("isFraud")
        flagged_index = headers.index("isFlaggedFraud")

        print("\n========== INITIAL DATA INVESTIGATION ==========")

        # Read transactions one by one
        for row in reader:

            total_transactions += 1

            # Check record length
            if len(row) != len(headers):
                incorrect_records += 1

            # Check missing values
            for i, column in enumerate(headers):

                if i >= len(row) or row[i].strip() == "":
                    missing_values[column] += 1

            # Count transaction types
            if type_index < len(row):

                transaction_type = row[type_index]

                transaction_types[transaction_type] = (
                    transaction_types.get(transaction_type, 0) + 1
                )

            # Count fraudulent and legitimate transactions
            if fraud_index < len(row):

                if row[fraud_index] == "1":
                    fraud_count += 1

                elif row[fraud_index] == "0":
                    legitimate_count += 1

            # Count flagged transactions
            if flagged_index < len(row):

                if row[flagged_index] == "1":
                    flagged_count += 1

    # Calculate fraud percentage
    fraud_percentage = (fraud_count / total_transactions) * 100

    # Display results
    print("\nTotal Transactions:", total_transactions)

    print("\n========== TRANSACTION TYPES ==========")

    for transaction_type, count in transaction_types.items():
        print(transaction_type, ":", count)

    print("\n========== FRAUD ANALYSIS ==========")

    print("Fraudulent Transactions:", fraud_count)

    print("Legitimate Transactions:", legitimate_count)

    print("Fraud Percentage:", round(fraud_percentage, 4), "%")

    print("\n========== EXISTING SYSTEM ANALYSIS ==========")

    print("Flagged Transactions:", flagged_count)

    print("\n========== MISSING VALUE ANALYSIS ==========")

    for column, count in missing_values.items():
        print(column, ":", count)

    print("\n========== RECORD QUALITY ==========")

    print("Records with incorrect column count:", incorrect_records)

    print("\nInvestigation completed successfully!")

else:

    print("Dataset not found!")
