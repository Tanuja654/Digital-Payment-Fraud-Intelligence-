# SQL Analysis – Digital Payment Fraud Intelligence

## Overview
MySQL was used to store, query, and analyse the digital payment transaction dataset to identify fraudulent transaction patterns and generate business insights.

## SQL Files

### 1. `database_schema.sql`
- Creates the project database and transactions table.
- Defines the structure and columns used to store transaction records.

### 2. `data_cleaning.sql`
- Performs data quality checks.
- Checks for missing values and inconsistencies.
- Helps understand the reliability of the transaction data.

### 3. `business_analysis.sql`
- Analyses fraudulent transactions by transaction type.
- Investigates fraud amounts and transaction patterns.
- Examines suspicious balance behaviour.
- Evaluates existing fraud detection performance.
- Creates SQL views for reporting and dashboard analysis.

## Key SQL Concepts Used
- SELECT statements
- WHERE conditions
- GROUP BY and ORDER BY
- Aggregate functions such as COUNT, SUM, and AVG
- CASE statements
- Subqueries
- CREATE VIEW

## Database
**Database name:** `digital_payment_fraud`

**Main table:** `transactions`

## Outcome
SQL analysis helped identify transaction types with higher fraud rates, understand fraudulent transaction amounts, and evaluate how effectively the existing fraud flag identified fraudulent cases.
