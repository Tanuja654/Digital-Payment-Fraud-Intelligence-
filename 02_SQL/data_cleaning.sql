-- SQL data validation and cleaning queries


-- Project: Digital Payment Fraud Intelligence & Evolution Tracker
-- SQL Data Quality Analysis

USE digital_payment_fraud;

-- 1. Check missing values in all columns

SELECT
    COUNT(*) AS total_transactions,
    SUM(step IS NULL) AS missing_step,
    SUM(type IS NULL) AS missing_type,
    SUM(amount IS NULL) AS missing_amount,
    SUM(nameOrig IS NULL) AS missing_sender,
    SUM(oldbalanceOrg IS NULL) AS missing_old_sender_balance,
    SUM(newbalanceOrig IS NULL) AS missing_new_sender_balance,
    SUM(nameDest IS NULL) AS missing_receiver,
    SUM(oldbalanceDest IS NULL) AS missing_old_receiver_balance,
    SUM(newbalanceDest IS NULL) AS missing_new_receiver_balance,
    SUM(isFraud IS NULL) AS missing_fraud_label,
    SUM(isFlaggedFraud IS NULL) AS missing_flag_label
FROM transactions;






-- 2. Check duplicate transactions

SELECT
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT CONCAT_WS('|',
        step,
        type,
        amount,
        nameOrig,
        oldbalanceOrg,
        newbalanceOrig,
        nameDest,
        oldbalanceDest,
        newbalanceDest,
        isFraud,
        isFlaggedFraud
    )) AS unique_transactions
FROM transactions;






-- 3. Check invalid transaction amounts

SELECT
    COUNT(*) AS total_transactions,
    SUM(amount < 0) AS negative_amounts,
    SUM(amount = 0) AS zero_amounts,
    MIN(amount) AS minimum_amount,
    MAX(amount) AS maximum_amount,
    AVG(amount) AS average_amount
FROM transactions;





-- 4. Investigate zero-amount transactions

SELECT
    type,
    isFraud,
    COUNT(*) AS transaction_count
FROM transactions
WHERE amount = 0
GROUP BY type, isFraud
ORDER BY transaction_count DESC;





-- 5. Check transaction types

SELECT
    type,
    COUNT(*) AS total_transactions,
    SUM(isFraud = 1) AS fraud_transactions,
    SUM(isFraud = 0) AS legitimate_transactions
FROM transactions
GROUP BY type
ORDER BY total_transactions DESC;





-- 6. Check fraud label validity

SELECT
    isFraud,
    COUNT(*) AS total_transactions
FROM transactions
GROUP BY isFraud
ORDER BY isFraud;







-- 7. Check existing fraud flag validity

SELECT
    isFlaggedFraud,
    COUNT(*) AS total_transactions
FROM transactions
GROUP BY isFlaggedFraud
ORDER BY isFlaggedFraud;





-- 8. Compare actual fraud labels with existing fraud flags

SELECT
    isFraud,
    isFlaggedFraud,
    COUNT(*) AS total_transactions
FROM transactions
GROUP BY isFraud, isFlaggedFraud
ORDER BY isFraud, isFlaggedFraud;





-- 9. Check transaction time steps

SELECT
    MIN(step) AS first_step,
    MAX(step) AS last_step,
    COUNT(DISTINCT step) AS unique_steps,
    COUNT(*) AS total_transactions
FROM transactions;





-- 10. Check invalid transaction types

SELECT
    type,
    COUNT(*) AS total_transactions
FROM transactions
WHERE type NOT IN (
    'PAYMENT',
    'TRANSFER',
    'CASH_OUT',
    'CASH_IN',
    'DEBIT'
)
OR type IS NULL
GROUP BY type;






-- 11. Check negative account balances

SELECT
    SUM(oldbalanceOrg < 0) AS negative_old_sender_balance,
    SUM(newbalanceOrig < 0) AS negative_new_sender_balance,
    SUM(oldbalanceDest < 0) AS negative_old_receiver_balance,
    SUM(newbalanceDest < 0) AS negative_new_receiver_balance
FROM transactions;





-- 12. Check transactions where amount exceeds sender balance

SELECT
    COUNT(*) AS total_transactions,
    SUM(amount > oldbalanceOrg) AS amount_greater_than_sender_balance,
    SUM(amount = oldbalanceOrg) AS amount_equal_to_sender_balance,
    SUM(amount < oldbalanceOrg) AS amount_less_than_sender_balance
FROM transactions;






-- 13. Investigate sender balance behaviour by fraud label

SELECT
    isFraud,
    COUNT(*) AS total_transactions,
    SUM(amount > oldbalanceOrg) AS amount_greater_than_balance,
    SUM(amount = oldbalanceOrg) AS amount_equal_to_balance,
    SUM(amount < oldbalanceOrg) AS amount_less_than_balance
FROM transactions
GROUP BY isFraud
ORDER BY isFraud;





-- 14. Investigate receiver balance behaviour by fraud label

SELECT
    isFraud,
    COUNT(*) AS total_transactions,
    SUM(newbalanceDest = oldbalanceDest) AS receiver_balance_unchanged,
    SUM(newbalanceDest > oldbalanceDest) AS receiver_balance_increased,
    SUM(newbalanceDest < oldbalanceDest) AS receiver_balance_decreased
FROM transactions
GROUP BY isFraud
ORDER BY isFraud;






-- 15. Check repeated sender accounts

SELECT
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT nameOrig) AS unique_sender_accounts,
    COUNT(DISTINCT nameDest) AS unique_receiver_accounts
FROM transactions;




'''

-- 16. Find top 10 frequently used sender accounts
-- STATUS: PENDING - Query timed out due to large dataset.

SELECT
    nameOrig,
    COUNT(*) AS total_transactions,
    SUM(isFraud = 1) AS fraud_transactions
FROM transactions
GROUP BY nameOrig
ORDER BY total_transactions DESC
LIMIT 10;


'''




-- 17. Check transaction type and fraud percentage

SELECT
    type,
    COUNT(*) AS total_transactions,
    SUM(isFraud = 1) AS fraud_transactions,
    ROUND(
        SUM(isFraud = 1) * 100.0 / COUNT(*), 4
    ) AS fraud_percentage
FROM transactions
GROUP BY type
ORDER BY fraud_percentage DESC;





-- 18. Analyse total fraud amount by transaction type

SELECT
    type,
    COUNT(*) AS fraud_transactions,
    SUM(amount) AS total_fraud_amount,
    ROUND(AVG(amount), 2) AS average_fraud_amount,
    ROUND(MAX(amount), 2) AS highest_fraud_amount
FROM transactions
WHERE isFraud = 1
GROUP BY type
ORDER BY total_fraud_amount DESC;





-- 19. Analyse fraud transactions by amount range

SELECT
    CASE
        WHEN amount <= 10000 THEN '0 - 10,000'
        WHEN amount <= 100000 THEN '10,001 - 100,000'
        WHEN amount <= 500000 THEN '100,001 - 500,000'
        WHEN amount <= 1000000 THEN '500,001 - 1,000,000'
        ELSE 'Above 1,000,000'
    END AS amount_range,
    COUNT(*) AS fraud_transactions,
    ROUND(SUM(amount), 2) AS total_fraud_amount
FROM transactions
WHERE isFraud = 1
GROUP BY amount_range
ORDER BY MIN(amount);










-- 20. Find top 10 time steps with highest fraud transactions

SELECT
    step,
    COUNT(*) AS fraud_transactions,
    ROUND(SUM(amount), 2) AS total_fraud_amount
FROM transactions
WHERE isFraud = 1
GROUP BY step
ORDER BY fraud_transactions DESC
LIMIT 10;







-- 21. Analyse fraud by transaction type and time step

SELECT
    step,
    type,
    COUNT(*) AS fraud_transactions,
    ROUND(SUM(amount), 2) AS total_fraud_amount
FROM transactions
WHERE isFraud = 1
GROUP BY step, type
ORDER BY fraud_transactions DESC
LIMIT 10;






-- 22. Evaluate existing fraud flagging system

SELECT
    isFraud,
    isFlaggedFraud,
    COUNT(*) AS total_transactions
FROM transactions
GROUP BY isFraud, isFlaggedFraud
ORDER BY isFraud, isFlaggedFraud;






-- 23. Calculate existing fraud flagging performance metrics

SELECT
    SUM(isFraud = 1 AND isFlaggedFraud = 1) AS correctly_flagged_fraud,
    SUM(isFraud = 0 AND isFlaggedFraud = 1) AS incorrectly_flagged,
    SUM(isFraud = 1 AND isFlaggedFraud = 0) AS missed_fraud,

    ROUND(
        SUM(isFraud = 1 AND isFlaggedFraud = 1) * 100.0 /
        SUM(isFraud = 1), 2
    ) AS detection_rate_percentage,

    ROUND(
        SUM(isFraud = 1 AND isFlaggedFraud = 1) * 100.0 /
        SUM(isFlaggedFraud = 1), 2
    ) AS precision_percentage

FROM transactions;








-- 24. Final transaction count verification

SELECT
    COUNT(*) AS total_transactions,
    SUM(isFraud = 1) AS total_fraud_transactions,
    SUM(isFraud = 0) AS total_legitimate_transactions,
    SUM(isFlaggedFraud = 1) AS total_flagged_transactions
FROM transactions;