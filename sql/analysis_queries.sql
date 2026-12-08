
-- Generative AI Healthcare Claims Analytics: Structured Query Language analysis
-- Table name: healthcare_claims

-- 1. Overall Key Performance Indicators
SELECT
    COUNT(*) AS total_claims,
    SUM(CASE WHEN claim_status = 'Denied' THEN 1 ELSE 0 END) AS denied_claims,
    ROUND(100.0 * SUM(CASE WHEN claim_status = 'Denied' THEN 1 ELSE 0 END) / COUNT(*), 2) AS denial_rate_percent,
    ROUND(SUM(paid_amount), 2) AS total_paid_amount,
    ROUND(AVG(processing_days), 2) AS average_processing_days
FROM healthcare_claims;

-- 2. Denials by reason
SELECT denial_reason, COUNT(*) AS denied_claims,
       ROUND(SUM(billed_amount), 2) AS denied_billed_amount
FROM healthcare_claims
WHERE claim_status = 'Denied'
GROUP BY denial_reason
ORDER BY denied_claims DESC;

-- 3. Monthly denial trend
SELECT DATE_TRUNC('month', claim_date) AS claim_month,
       COUNT(*) AS total_claims,
       SUM(CASE WHEN claim_status = 'Denied' THEN 1 ELSE 0 END) AS denied_claims,
       ROUND(100.0 * SUM(CASE WHEN claim_status = 'Denied' THEN 1 ELSE 0 END) / COUNT(*), 2) AS denial_rate_percent,
       ROUND(SUM(paid_amount), 2) AS paid_amount
FROM healthcare_claims
GROUP BY DATE_TRUNC('month', claim_date)
ORDER BY claim_month;

-- 4. Provider performance
SELECT provider_type, COUNT(*) AS total_claims,
       ROUND(100.0 * SUM(CASE WHEN claim_status = 'Denied' THEN 1 ELSE 0 END) / COUNT(*), 2) AS denial_rate_percent,
       ROUND(AVG(processing_days), 2) AS average_processing_days
FROM healthcare_claims
GROUP BY provider_type
ORDER BY denial_rate_percent DESC;

-- 5. State performance
SELECT state, COUNT(*) AS total_claims,
       ROUND(SUM(paid_amount), 2) AS paid_amount,
       ROUND(100.0 * SUM(CASE WHEN claim_status = 'Denied' THEN 1 ELSE 0 END) / COUNT(*), 2) AS denial_rate_percent
FROM healthcare_claims
GROUP BY state
ORDER BY paid_amount DESC;
