# Dataset – Digital Payment Fraud Intelligence

## Dataset Overview
This project uses a simulated digital payment transaction dataset containing approximately 6.36 million transaction records.

## Dataset Details
- **File name:** `transactions.csv`
- **Total records:** 6,362,620
- **Total columns:** 11
- **Format:** CSV

## Important Columns
- `step` – Simulated time step of the transaction.
- `type` – Transaction type, such as TRANSFER, CASH_OUT, PAYMENT, DEBIT, and CASH_IN.
- `amount` – Transaction amount.
- `nameOrig` – Sender account identifier.
- `nameDest` – Receiver account identifier.
- `oldbalanceOrg` and `newbalanceOrig` – Sender balance before and after the transaction.
- `oldbalanceDest` and `newbalanceDest` – Receiver balance before and after the transaction.
- `isFraud` – Indicates whether the transaction is labelled fraudulent (1) or legitimate (0).
- `isFlaggedFraud` – Indicates whether the existing system flagged the transaction.

## Important Note
The dataset contains simulated transactions. It is used for educational and analytical purposes and does not represent confirmed real-world banking fraud.

## Data Availability
The raw dataset is not uploaded to this repository because of its large file size. The analysis scripts and project documentation are provided separately.
