-- Database schema for AI Digital Payment Fraud Intelligence project


-- Project: Digital Payment Fraud Intelligence & Evolution Tracker


-- Create database
CREATE DATABASE IF NOT EXISTS digital_payment_fraud;

-- Select database
USE digital_payment_fraud;

-- Create transactions table
CREATE TABLE IF NOT EXISTS transactions (
    step INT,
    type VARCHAR(20),
    amount DECIMAL(20,2),
    nameOrig VARCHAR(30),
    oldbalanceOrg DECIMAL(20,2),
    newbalanceOrig DECIMAL(20,2),
    nameDest VARCHAR(30),
    oldbalanceDest DECIMAL(20,2),
    newbalanceDest DECIMAL(20,2),
    isFraud TINYINT,
    isFlaggedFraud TINYINT
);


