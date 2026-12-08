# Generative Artificial Intelligence Healthcare Claims Analytics Assistant

A Data Analyst portfolio project that combines healthcare claims analytics, Structured Query Language, Python, dashboard reporting, and a Generative Artificial Intelligence-style natural-language assistant.

> **Data note:** This project uses synthetic data created for portfolio demonstration. It does not contain real patient, member, employer, or client data.

![Dashboard](outputs/dashboard.png)

## Business Problem
Healthcare organizations lose revenue and operational time when claims are denied or delayed. This project identifies denial patterns, high-risk provider groups, state-level paid-amount concentration, processing delays, and revenue-recovery opportunities.

## Tools and Skills
- Python and Pandas for data cleaning, analysis, and automation
- Structured Query Language for Key Performance Indicator and trend analysis
- Microsoft Excel for dashboard-ready summary tables
- Matplotlib for dashboard visualization
- Natural-language question answering and insight generation
- Prompt design for executive summaries and natural-language-to-Structured Query Language workflows
- Healthcare claims, denial management, provider performance, and revenue-cycle analytics

## Dataset
- 6,000 synthetic healthcare claims
- January 2025 to November 2026
- Fields include claim status, denial reason, provider type, diagnosis category, procedure category, plan type, state, billed amount, allowed amount, paid amount, and processing days

## Key Findings
- Analyzed 6,000 synthetic healthcare claims; overall denial rate is 13.48%.
- Missing Prior Authorization is the leading denial reason with 245 denied claims (30.28% of all denials).
- Laboratory providers have the highest denial rate at 18.72%.
- Florida has the highest paid amount at $1,201,943.28.
- Average claim processing time is 20.27 days.
- Denied claims represent $1,524,004.51 in billed amount, highlighting revenue-recovery opportunity.

## Generative Artificial Intelligence Assistant
The assistant accepts business questions, selects the correct analytics operation, calculates the answer from the dataset, and generates a plain-English insight with a recommendation.

Example questions:
- What is the denial rate?
- Which denial reason is highest?
- Which state has the highest paid amount?
- Which provider type has the highest denial rate?
- What is the average processing time?

Run it with:

```bash
python python/genai_data_analyst_assistant.py
```

## Project Structure
```text
data/       Synthetic healthcare claims dataset
sql/        Structured Query Language analysis queries
python/     Analysis and Generative Artificial Intelligence assistant code
outputs/    Dashboard, Excel workbook, Key Performance Indicator files, and insights
docs/       Prompt templates and project documentation
```

## How to Run
```bash
pip install -r requirements.txt
python python/analyze_claims.py
python python/genai_data_analyst_assistant.py
```

## Future Enhancements
- Connect the assistant to Azure OpenAI for open-ended question understanding
- Add Retrieval-Augmented Generation over payer policy and claim-submission documents
- Build an interactive Power BI dashboard
- Add automated data-quality checks and scheduled refresh
- Add denial-risk prediction using machine learning

## Author
Koteswarrao Jamalapuram — Data Analyst
