


import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    fraud_count = 0
    legitimate_count = 0

    fraud_balance_mismatch = 0
    legitimate_balance_mismatch = 0

    fraud_sender_zero_balance = 0
    legitimate_sender_zero_balance = 0

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)
        headers = next(reader)

        amount_index = headers.index("amount")
        old_balance_index = headers.index("oldbalanceOrg")
        new_balance_index = headers.index("newbalanceOrig")
        fraud_index = headers.index("isFraud")

        for row in reader:

            amount = float(row[amount_index])
            old_balance = float(row[old_balance_index])
            new_balance = float(row[new_balance_index])

            is_fraud = row[fraud_index]

            expected_balance = old_balance - amount

            if is_fraud == "1":

                fraud_count += 1

                if abs(expected_balance - new_balance) > 0.01:
                    fraud_balance_mismatch += 1

                if new_balance == 0:
                    fraud_sender_zero_balance += 1

            else:

                legitimate_count += 1

                if abs(expected_balance - new_balance) > 0.01:
                    legitimate_balance_mismatch += 1

                if new_balance == 0:
                    legitimate_sender_zero_balance += 1

    print("\n========== FRAUD BALANCE ANALYSIS ==========")

    print("Fraud Transactions:", fraud_count)

    print("Fraud Balance Mismatches:", fraud_balance_mismatch)

    print("Fraud Transactions With Zero Sender Balance:", fraud_sender_zero_balance)

    print("\n========== LEGITIMATE BALANCE ANALYSIS ==========")

    print("Legitimate Transactions:", legitimate_count)

    print("Legitimate Balance Mismatches:", legitimate_balance_mismatch)

    print("Legitimate Transactions With Zero Sender Balance:", legitimate_sender_zero_balance)

    print("\nAnalysis completed successfully!")

else:

    print("Dataset not found!")
