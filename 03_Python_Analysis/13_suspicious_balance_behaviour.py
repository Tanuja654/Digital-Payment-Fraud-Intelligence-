


import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    fraud_total = 0
    legitimate_total = 0

    fraud_sender_zero = 0
    legitimate_sender_zero = 0

    fraud_receiver_unchanged = 0
    legitimate_receiver_unchanged = 0

    fraud_sender_mismatch = 0
    legitimate_sender_mismatch = 0

    fraud_receiver_mismatch = 0
    legitimate_receiver_mismatch = 0

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)
        headers = next(reader)

        amount_index = headers.index("amount")
        old_org_index = headers.index("oldbalanceOrg")
        new_org_index = headers.index("newbalanceOrig")
        old_dest_index = headers.index("oldbalanceDest")
        new_dest_index = headers.index("newbalanceDest")
        fraud_index = headers.index("isFraud")

        for row in reader:

            amount = float(row[amount_index])

            old_org = float(row[old_org_index])
            new_org = float(row[new_org_index])

            old_dest = float(row[old_dest_index])
            new_dest = float(row[new_dest_index])

            is_fraud = row[fraud_index]

            expected_sender_balance = old_org - amount
            expected_receiver_balance = old_dest + amount

            sender_mismatch = abs(new_org - expected_sender_balance) > 0.01
            receiver_unchanged = old_dest == new_dest
            receiver_mismatch = abs(new_dest - expected_receiver_balance) > 0.01

            if is_fraud == "1":

                fraud_total += 1

                if new_org == 0:
                    fraud_sender_zero += 1

                if receiver_unchanged:
                    fraud_receiver_unchanged += 1

                if sender_mismatch:
                    fraud_sender_mismatch += 1

                if receiver_mismatch:
                    fraud_receiver_mismatch += 1

            else:

                legitimate_total += 1

                if new_org == 0:
                    legitimate_sender_zero += 1

                if receiver_unchanged:
                    legitimate_receiver_unchanged += 1

                if sender_mismatch:
                    legitimate_sender_mismatch += 1

                if receiver_mismatch:
                    legitimate_receiver_mismatch += 1

    print("\n========== SUSPICIOUS BALANCE BEHAVIOUR ANALYSIS ==========")

    print("\nFRAUDULENT TRANSACTIONS")

    print("Total Fraud Transactions:", fraud_total)

    print("Sender Balance Zero:", fraud_sender_zero)
    print("Sender Balance Zero Percentage:",
          round((fraud_sender_zero / fraud_total) * 100, 2), "%")

    print("Receiver Balance Unchanged:", fraud_receiver_unchanged)
    print("Receiver Balance Unchanged Percentage:",
          round((fraud_receiver_unchanged / fraud_total) * 100, 2), "%")

    print("Sender Balance Mismatches:", fraud_sender_mismatch)
    print("Receiver Balance Mismatches:", fraud_receiver_mismatch)

    print("\nLEGITIMATE TRANSACTIONS")

    print("Total Legitimate Transactions:", legitimate_total)

    print("Sender Balance Zero:", legitimate_sender_zero)
    print("Sender Balance Zero Percentage:",
          round((legitimate_sender_zero / legitimate_total) * 100, 2), "%")

    print("Receiver Balance Unchanged:", legitimate_receiver_unchanged)
    print("Receiver Balance Unchanged Percentage:",
          round((legitimate_receiver_unchanged / legitimate_total) * 100, 2), "%")

    print("Sender Balance Mismatches:", legitimate_sender_mismatch)
    print("Receiver Balance Mismatches:", legitimate_receiver_mismatch)

    print("\nAnalysis completed successfully!")

else:
    print("Dataset not found!")
