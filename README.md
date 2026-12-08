# Digital Payment Fraud Intelligence & Evolution Tracker

## Project Overview
This is an end-to-end data analytics project that investigates digital payment transactions to identify fraud patterns, understand transaction risks, and evaluate existing fraud detection performance.

The project uses Python, MySQL, and Power BI to analyse transaction behaviour and present meaningful business insights through data analysis and visualisation.

## Problem Statement
Digital payment fraud can cause significant financial losses. The objective of this project is to analyse transaction data, identify patterns associated with fraudulent transactions, and understand where existing fraud detection may be missing suspicious activity.

## Tools & Technologies
- **Python:** Data understanding, data analysis, and fraud pattern investigation.
- **MySQL:** Data storage, SQL queries, and business analysis.
- **Power BI:** Interactive dashboard and data visualisation.

## Project Workflow
1. **Data Understanding:** Examined the dataset structure, transaction types, and fraud labels.
2. **Python Analysis:** Analysed fraud amounts, transaction types, time patterns, account behaviour, and detection performance.
3. **SQL Analysis:** Created queries and views to investigate fraud patterns and answer business questions.
4. **Power BI Dashboard:** Developed visualisations to communicate key findings and fraud trends.

## Dataset
The project uses a simulated digital payment transaction dataset containing approximately 6.36 million transaction records.

The dataset includes transaction details, sender and receiver balances, transaction types, and fraud indicators.

## Key Findings
- Analysed **6,362,620 transactions**.
- Identified **8,213 fraudulent transactions** in the dataset.
- TRANSFER transactions had a higher fraud rate than other transaction types.
- CASH_OUT transactions had the highest number of fraudulent cases.
- Existing fraud flags identified only a small proportion of the fraud cases in the dataset.

## Repository Structure
- `01_Dataset/` – Dataset files
- `02_Excel_Analysis/` – Excel analysis
- `03_SQL_Analysis/` – SQL scripts and queries
- `04_Python_Analysis/` – Python analysis scripts
- `05_PowerBI/` – Power BI dashboard and access link
- `06_Reports/` – Project reports and documentation

## Important Note
This project uses simulated transaction data. The findings represent patterns in the supplied dataset and should not be interpreted as confirmed real-world banking fraud.

## Project Status
The Python and SQL analysis scripts and initial Power BI dashboard are available in this repository. The project documentation and dashboard may be updated as the project improves.
