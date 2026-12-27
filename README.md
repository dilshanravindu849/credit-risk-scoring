# Credit Risk Scoring

The project calculates credit risk scores and loan default status based on the German Credit dataset. It uses features such as age, loan duration, job, and credit amount to produce a binary label (good/bad). The predicted probability is the main output: it is checked against observed default rates (calibration) before being converted into a final decision with a cost-sensitive threshold. This matters because accepting a bad applicant can cause roughly 5 times more damage than rejecting a good applicant. The project includes a SQL cleaning pipeline, a logistic scorecard with odds ratios and confidence intervals, a GBM comparison, a fairness audit, survival analysis, a FastAPI scoring endpoint, and a Power BI dashboard.

## Status

v0.1 in progress (vacation sprint)

## Stack

Python, DuckDB + SQL, scikit-learn, statsmodels, FastAPI, Docker, GitHub Actions, pytest, Power BI

## Data

German Credit (Statlog), UCI Machine Learning Repository. 1,000 rows, 20 features, 70/30 good/bad split, built-in 5:1 cost matrix.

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

