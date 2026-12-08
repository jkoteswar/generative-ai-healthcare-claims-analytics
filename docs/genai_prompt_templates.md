
# Generative Artificial Intelligence Prompt Templates

## Executive summary prompt
You are a healthcare Data Analyst. Using only the supplied Key Performance Indicator table, write a five-bullet executive summary. Mention denial rate, top denial reason, highest-risk provider type, paid amount, processing time, business impact, and one recommended action for each insight. Do not invent numbers.

## Natural-language-to-Structured Query Language prompt
Convert the business question into a read-only Structured Query Language query for the healthcare_claims table. Use only approved columns. Return the query, a one-line explanation, and the expected output columns. Never generate INSERT, UPDATE, DELETE, or DROP statements.

## Insight generation prompt
Explain the result in simple business language. Separate the finding, evidence, business impact, and recommended next action. Clearly label synthetic or sample data when applicable.
