


import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    sender_fraud = {}
    receiver_fraud = {}

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)
        headers = next(reader)

        sender_index = headers.index("nameOrig")
        receiver_index = headers.index("nameDest")
        fraud_index = headers.index("isFraud")

        for row in reader:

            sender = row[sender_index]
            receiver = row[receiver_index]
            is_fraud = row[fraud_index]

            if is_fraud == "1":

                sender_fraud[sender] = sender_fraud.get(sender, 0) + 1

                receiver_fraud[receiver] = receiver_fraud.get(receiver, 0) + 1

    print("\n========== FRAUD ACCOUNT SUMMARY ==========")

    print("Unique Fraud Sender Accounts:", len(sender_fraud))

    print("Unique Fraud Receiver Accounts:", len(receiver_fraud))

    print("\n========== TOP 10 FRAUD SENDERS ==========")

    top_senders = sorted(
        sender_fraud.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for account, count in top_senders[:10]:

        print("Sender Account:", account)
        print("Fraud Transactions:", count)

    print("\n========== TOP 10 FRAUD RECEIVERS ==========")

    top_receivers = sorted(
        receiver_fraud.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for account, count in top_receivers[:10]:

        print("Receiver Account:", account)
        print("Fraud Transactions:", count)

    print("\nAnalysis completed successfully!")

else:

    print("Dataset not found!")
