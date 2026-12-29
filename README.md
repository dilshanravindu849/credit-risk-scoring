# Credit Risk Scoring

The project predicts credit card default risk using the Default of Credit Card Clients dataset. It uses features such as age, sex, credit limit, repayment status, and six months of bill and payment history to produce a binary label (default / no default). The predicted probability is the main output: it is checked against observed default rates (calibration) before being converted into a final decision with a cost-sensitive threshold. The dataset has no built-in cost matrix, so we assume a 5:1 cost ratio — approving a defaulter costs roughly 5 times more than rejecting a good applicant — and report a sensitivity sweep over alternative ratios. The project includes a SQL cleaning pipeline, a logistic scorecard with odds ratios and confidence intervals, a GBM comparison, a fairness audit, discrete-time survival analysis of time to first delinquency, a FastAPI scoring endpoint, and a Power BI dashboard.

## Status

v0.1 in progress (vacation sprint) 

## Stack

Python, DuckDB + SQL, scikit-learn, statsmodels, FastAPI, Docker, GitHub Actions, pytest, Power BI

## Data

Default of Credit Card Clients, UCI Machine Learning Repository (CC BY 4.0). 30,000 rows, 23 features, 78/22 no-default/default split, six months of repayment status, bill amounts, and payment amounts. No built-in cost matrix; a 5:1 cost ratio is assumed with a sensitivity sweep.

## Project Structure

```
credit_risk/   # package: pipeline, scorecard, calibration, API
data/          # raw (fetched) and processed (regenerated)
models/        # trained artifacts (gitignored)
notes/         # work_log, qa_log, backlog, design, math, cs, code_explanations
reports/       # model card, risk memo, figures
sql/           # SQL cleaning and feature pipeline
tests/         # pytest suite
scripts/       # data fetch and utility scripts
```

