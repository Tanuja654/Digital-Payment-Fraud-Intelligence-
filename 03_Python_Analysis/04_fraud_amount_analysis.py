


import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    fraud_count = 0
    legitimate_count = 0

    fraud_total_amount = 0
    legitimate_total_amount = 0

    fraud_min_amount = float("inf")
    fraud_max_amount = 0

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)
        headers = next(reader)

        amount_index = headers.index("amount")
        fraud_index = headers.index("isFraud")

        for row in reader:

            amount = float(row[amount_index])
            is_fraud = row[fraud_index]

            if is_fraud == "1":

                fraud_count += 1
                fraud_total_amount += amount

                if amount < fraud_min_amount:
                    fraud_min_amount = amount

                if amount > fraud_max_amount:
                    fraud_max_amount = amount

            else:

                legitimate_count += 1
                legitimate_total_amount += amount

    fraud_average = fraud_total_amount / fraud_count
    legitimate_average = legitimate_total_amount / legitimate_count

    print("\n========== FRAUD AMOUNT ANALYSIS ==========")

    print("Fraud Transactions:", fraud_count)
    print("Minimum Fraud Amount:", round(fraud_min_amount, 2))
    print("Maximum Fraud Amount:", round(fraud_max_amount, 2))
    print("Average Fraud Amount:", round(fraud_average, 2))
    print("Total Fraud Amount:", round(fraud_total_amount, 2))

    print("\n========== LEGITIMATE AMOUNT ANALYSIS ==========")

    print("Legitimate Transactions:", legitimate_count)
    print("Average Legitimate Amount:", round(legitimate_average, 2))
    print("Total Legitimate Amount:", round(legitimate_total_amount, 2))

    print("\nAnalysis completed successfully!")

else:

    print("Dataset not found!")
