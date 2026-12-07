-- SQL business analysis queries


-- Project: Digital Payment Fraud Intelligence & Evolution Tracker
-- SQL Business Analysis

USE digital_payment_fraud;

-- 1. Identify transaction types with the highest fraud rate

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



-- 2. Analyse financial impact of fraud by transaction type

SELECT
    type,
    COUNT(*) AS fraud_transactions,
    ROUND(SUM(amount), 2) AS total_fraud_amount,
    ROUND(AVG(amount), 2) AS average_fraud_amount
FROM transactions
WHERE isFraud = 1
GROUP BY type
ORDER BY total_fraud_amount DESC;





-- 3. Identify time steps with highest fraud activity

SELECT
    step,
    COUNT(*) AS fraud_transactions,
    ROUND(SUM(amount), 2) AS total_fraud_amount
FROM transactions
WHERE isFraud = 1
GROUP BY step
ORDER BY fraud_transactions DESC
LIMIT 10;






-- 4. Analyse fraud by transaction amount range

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






-- 5. Evaluate existing fraud detection system

SELECT
    SUM(isFraud = 1 AND isFlaggedFraud = 1)
        AS correctly_flagged_fraud,

    SUM(isFraud = 0 AND isFlaggedFraud = 1)
        AS incorrectly_flagged,

    SUM(isFraud = 1 AND isFlaggedFraud = 0)
        AS missed_fraud,

    ROUND(
        SUM(isFraud = 1 AND isFlaggedFraud = 1) * 100.0 /
        SUM(isFraud = 1), 2
    ) AS detection_rate_percentage,

    ROUND(
        SUM(isFraud = 1 AND isFlaggedFraud = 1) * 100.0 /
        SUM(isFlaggedFraud = 1), 2
    ) AS precision_percentage

FROM transactions;





-- 6. Analyse sender balance behaviour in fraudulent transactions

SELECT
    CASE
        WHEN amount = oldbalanceOrg
            THEN 'Amount equals sender balance'

        WHEN amount > oldbalanceOrg
            THEN 'Amount exceeds sender balance'

        WHEN amount < oldbalanceOrg
            THEN 'Amount is less than sender balance'
    END AS sender_balance_behaviour,

    COUNT(*) AS fraud_transactions,

    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM transactions WHERE isFraud = 1),
        2
    ) AS fraud_percentage

FROM transactions
WHERE isFraud = 1
GROUP BY sender_balance_behaviour
ORDER BY fraud_transactions DESC;







-- 7. Analyse receiver balance behaviour in fraudulent transactions

SELECT
    CASE
        WHEN newbalanceDest = oldbalanceDest
            THEN 'Receiver balance unchanged'

        WHEN newbalanceDest > oldbalanceDest
            THEN 'Receiver balance increased'

        WHEN newbalanceDest < oldbalanceDest
            THEN 'Receiver balance decreased'
    END AS receiver_balance_behaviour,

    COUNT(*) AS fraud_transactions,

    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM transactions WHERE isFraud = 1),
        2
    ) AS fraud_percentage

FROM transactions
WHERE isFraud = 1
GROUP BY receiver_balance_behaviour
ORDER BY fraud_transactions DESC;






-- 8. Analyse each transaction type's contribution to total fraud

SELECT
    type,

    COUNT(*) AS fraud_transactions,

    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM transactions WHERE isFraud = 1),
        2
    ) AS contribution_percentage

FROM transactions
WHERE isFraud = 1
GROUP BY type
ORDER BY fraud_transactions DESC;






