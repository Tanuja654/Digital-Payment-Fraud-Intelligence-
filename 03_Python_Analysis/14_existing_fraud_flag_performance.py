


import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    total_transactions = 0
    total_fraud = 0
    total_legitimate = 0

    total_flagged = 0
    correctly_flagged_fraud = 0
    incorrectly_flagged_legitimate = 0

    fraud_not_flagged = 0
    legitimate_not_flagged = 0

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)
        headers = next(reader)

        fraud_index = headers.index("isFraud")
        flagged_index = headers.index("isFlaggedFraud")

        for row in reader:

            total_transactions += 1

            is_fraud = row[fraud_index]
            is_flagged = row[flagged_index]

            if is_fraud == "1":

                total_fraud += 1

                if is_flagged == "1":
                    correctly_flagged_fraud += 1
                else:
                    fraud_not_flagged += 1

            else:

                total_legitimate += 1

                if is_flagged == "1":
                    incorrectly_flagged_legitimate += 1
                else:
                    legitimate_not_flagged += 1

            if is_flagged == "1":
                total_flagged += 1

    detection_rate = (correctly_flagged_fraud / total_fraud) * 100

    precision = (correctly_flagged_fraud / total_flagged) * 100

    missed_fraud_percentage = (fraud_not_flagged / total_fraud) * 100

    print("\n========== EXISTING FRAUD FLAG PERFORMANCE ==========")

    print("\nTRANSACTION SUMMARY")

    print("Total Transactions:", total_transactions)
    print("Total Fraud Transactions:", total_fraud)
    print("Total Legitimate Transactions:", total_legitimate)

    print("\nFLAGGING SYSTEM PERFORMANCE")

    print("Total Flagged Transactions:", total_flagged)
    print("Correctly Flagged Fraud:", correctly_flagged_fraud)
    print("Incorrectly Flagged Legitimate:", incorrectly_flagged_legitimate)

    print("Fraud Transactions Not Flagged:", fraud_not_flagged)
    print("Legitimate Transactions Not Flagged:", legitimate_not_flagged)

    print("\nPERFORMANCE METRICS")

    print("Fraud Detection Rate:",
          round(detection_rate, 2), "%")

    print("Precision:",
          round(precision, 2), "%")

    print("Missed Fraud Percentage:",
          round(missed_fraud_percentage, 2), "%")

    print("\nAnalysis completed successfully!")

else:
    print("Dataset not found!")
