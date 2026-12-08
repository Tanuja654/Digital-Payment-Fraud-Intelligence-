

import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    amount_ranges = {
        "0 - 10,000": 0,
        "10,001 - 100,000": 0,
        "100,001 - 500,000": 0,
        "500,001 - 1,000,000": 0,
        "Above 1,000,000": 0
    }

    total_fraud = 0

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)
        headers = next(reader)

        amount_index = headers.index("amount")
        fraud_index = headers.index("isFraud")

        for row in reader:

            amount = float(row[amount_index])
            is_fraud = row[fraud_index]

            if is_fraud == "1":

                total_fraud += 1

                if amount <= 10000:

                    amount_ranges["0 - 10,000"] += 1

                elif amount <= 100000:

                    amount_ranges["10,001 - 100,000"] += 1

                elif amount <= 500000:

                    amount_ranges["100,001 - 500,000"] += 1

                elif amount <= 1000000:

                    amount_ranges["500,001 - 1,000,000"] += 1

                else:

                    amount_ranges["Above 1,000,000"] += 1

    print("\n========== FRAUD AMOUNT RANGE ANALYSIS ==========")

    for amount_range, count in amount_ranges.items():

        percentage = (count / total_fraud) * 100

        print("\nAmount Range:", amount_range)
        print("Fraud Transactions:", count)
        print("Percentage:", round(percentage, 2), "%")

    print("\nTotal Fraud Transactions:", total_fraud)

    print("\nAnalysis completed successfully!")

else:

    print("Dataset not found!")
