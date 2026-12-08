



import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    total_transactions = 0
    total_fraud = 0
    total_legitimate = 0

    total_fraud_amount = 0
    total_legitimate_amount = 0

    fraud_by_type = {}
    fraud_amount_ranges = {
        "0 - 10,000": 0,
        "10,001 - 100,000": 0,
        "100,001 - 500,000": 0,
        "500,001 - 1,000,000": 0,
        "Above 1,000,000": 0
    }

    total_flagged = 0
    correctly_flagged = 0

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)
        headers = next(reader)

        type_index = headers.index("type")
        amount_index = headers.index("amount")
        fraud_index = headers.index("isFraud")
        flagged_index = headers.index("isFlaggedFraud")

        for row in reader:

            total_transactions += 1

            transaction_type = row[type_index]
            amount = float(row[amount_index])
            is_fraud = row[fraud_index]
            is_flagged = row[flagged_index]

            if is_fraud == "1":

                total_fraud += 1
                total_fraud_amount += amount

                if transaction_type not in fraud_by_type:
                    fraud_by_type[transaction_type] = 0

                fraud_by_type[transaction_type] += 1

                if amount <= 10000:
                    fraud_amount_ranges["0 - 10,000"] += 1
                elif amount <= 100000:
                    fraud_amount_ranges["10,001 - 100,000"] += 1
                elif amount <= 500000:
                    fraud_amount_ranges["100,001 - 500,000"] += 1
                elif amount <= 1000000:
                    fraud_amount_ranges["500,001 - 1,000,000"] += 1
                else:
                    fraud_amount_ranges["Above 1,000,000"] += 1

                if is_flagged == "1":
                    correctly_flagged += 1

            else:

                total_legitimate += 1
                total_legitimate_amount += amount

            if is_flagged == "1":
                total_flagged += 1

    fraud_percentage = (total_fraud / total_transactions) * 100

    legitimate_percentage = (total_legitimate / total_transactions) * 100

    fraud_detection_rate = (correctly_flagged / total_fraud) * 100

    precision = (correctly_flagged / total_flagged) * 100

    average_fraud_amount = total_fraud_amount / total_fraud

    average_legitimate_amount = total_legitimate_amount / total_legitimate

    highest_risk_type = max(
        fraud_by_type,
        key=fraud_by_type.get
    )

    print("\n========== FINAL FRAUD INTELLIGENCE SUMMARY ==========")

    print("\n1. DATASET OVERVIEW")

    print("Total Transactions:", total_transactions)
    print("Fraud Transactions:", total_fraud)
    print("Legitimate Transactions:", total_legitimate)

    print("Fraud Percentage:", round(fraud_percentage, 4), "%")
    print("Legitimate Percentage:", round(legitimate_percentage, 4), "%")

    print("\n2. FRAUD AMOUNT ANALYSIS")

    print("Total Fraud Transaction Amount:", round(total_fraud_amount, 2))
    print("Average Fraud Transaction Amount:", round(average_fraud_amount, 2))
    print("Average Legitimate Transaction Amount:", round(average_legitimate_amount, 2))

    print("\n3. FRAUD BY TRANSACTION TYPE")

    for transaction_type, count in sorted(
        fraud_by_type.items(),
        key=lambda item: item[1],
        reverse=True
    ):

        percentage = (count / total_fraud) * 100

        print(transaction_type, ":", count, "(", round(percentage, 2), "% )")

    print("\nHighest Fraud Count Transaction Type:", highest_risk_type)

    print("\n4. FRAUD AMOUNT RANGE DISTRIBUTION")

    for amount_range, count in fraud_amount_ranges.items():

        percentage = (count / total_fraud) * 100

        print(amount_range, ":", count, "(", round(percentage, 2), "% )")

    print("\n5. EXISTING FRAUD FLAG PERFORMANCE")

    print("Total Flagged Transactions:", total_flagged)
    print("Correctly Flagged Fraud:", correctly_flagged)
    print("Fraud Detection Rate:", round(fraud_detection_rate, 2), "%")
    print("Precision:", round(precision, 2), "%")

    print("\n========== PROJECT ANALYSIS COMPLETED ==========")

else:
    print("Dataset not found!")
