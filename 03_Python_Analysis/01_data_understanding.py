


import csv
import os

file_path = "../01_Dataset/raw/paysim dataset.csv"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.reader(file)

        # Read column names
        headers = next(reader)

        print("\n========== DATASET INFORMATION ==========")

        # Total columns
        print("Total Columns:", len(headers))

        # Display column names
        print("\nColumn Names:")

        for column in headers:
            print(column)

        # Count transactions and collect first 5 records
        total_rows = 0
        first_five_records = []

        for row in reader:
            total_rows += 1

            if total_rows <= 5:
                first_five_records.append(row)

        print("\nTotal Transactions:", total_rows)

        print("\n========== FIRST 5 RECORDS ==========")

        for record in first_five_records:
            print(record)

else:
    print("Dataset not found!")
