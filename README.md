# Log & Cost Analyzer

## Description
A Python project that analyzes application logs and billing data to identify noisy services and teams exceeding their budgets.

## Features
- Parses application log files.
- Counts ERROR and WARNING messages by service.
- Skips malformed log entries.
- Calculates total costs and budgets by team.
- Identifies teams over budget.
- Generates report.json and report.csv.

## Requirements
- Python 3.10 or newer.
- tabulate

## Installation
```bash
python -m venv .venv
pip install -r requirements.txt
```

## How to Run
```bash
python main.py app.log billing.csv
```

## Files
- main.py
- parsers.py
- report.py
- app.log
- billing.csv
- requirements.txt