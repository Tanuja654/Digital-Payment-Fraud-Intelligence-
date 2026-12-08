



import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    fraud_sender = {}
    fraud_receiver = {}

    legitimate_sender = {}
    legitimate_receiver = {}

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

            sender_type = sender[0]
            receiver_type = receiver[0]

            if is_fraud == "1":

                fraud_sender[sender_type] = fraud_sender.get(sender_type, 0) + 1

                fraud_receiver[receiver_type] = fraud_receiver.get(receiver_type, 0) + 1

            else:

                legitimate_sender[sender_type] = legitimate_sender.get(sender_type, 0) + 1

                legitimate_receiver[receiver_type] = legitimate_receiver.get(receiver_type, 0) + 1

    print("\n========== FRAUD SENDER ACCOUNT ANALYSIS ==========")

    for account_type, count in fraud_sender.items():

        print(account_type, "Accounts:", count)

    print("\n========== FRAUD RECEIVER ACCOUNT ANALYSIS ==========")

    for account_type, count in fraud_receiver.items():

        print(account_type, "Accounts:", count)

    print("\n========== LEGITIMATE SENDER ACCOUNT ANALYSIS ==========")

    for account_type, count in legitimate_sender.items():

        print(account_type, "Accounts:", count)

    print("\n========== LEGITIMATE RECEIVER ACCOUNT ANALYSIS ==========")

    for account_type, count in legitimate_receiver.items():

        print(account_type, "Accounts:", count)

    print("\nAnalysis completed successfully!")

else:

    print("Dataset not found!")
