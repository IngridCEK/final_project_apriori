# Market Basket Analysis with Apriori and Airflow

## 1. Project Overview

This project implements a **mini data mining pipeline** orchestrated with **Apache Airflow** to perform **market basket analysis** using the **Apriori algorithm**.  
The goal is to simulate a small retail store where each transaction contains a list of purchased items, and automatically:

1. Ingest daily transactions (CSV)
2. Clean and preprocess the items
3. Run the Apriori algorithm
4. Generate frequent itemsets and association rules
5. Produce a daily summary report

This follows the requirements of the *Final Individual Project – Data Mining* (Airflow + Apriori).:contentReference[oaicite:1]{index=1}  

---

## 2. Dataset

The dataset is **simulated** and stored in:

- `data/raw/transactions.csv`

Each row represents one transaction:

```text
TransactionID,Items
1,"Bread,Milk,Butter"
2,"Bread,Milk,Cheese"
...

## 3. Project structure
final_project_apriori/
  dags/
    market_basket_dag.py        # Airflow DAG
  data/
    raw/
      transactions.csv          # simulated daily transactions
    processed/
      cleaned_transactions.json # list of lists of items
  results/
    frequent_itemsets.csv       # Apriori frequent itemsets
    association_rules.csv       # association rules (support, confidence, lift)
    daily_report.md             # human-readable daily report
  scripts/
    load_and_clean.py           # Extract & Load task logic
    apriori_algo.py             # Apriori implementation
    generate_report.py          # Reporting task
  logs/
  plugins/
  docker-compose.yml
  README.md

# How to run the proyect 
start airflow: docker compose up
airflow will be avaiable at: http://localhost:8085
Login with username: admin  password: r3q85VyY6rf2Z5Kb


5. DAG Description (Task by Task)

The DAG file is dags/market_basket_dag.py.

5.1. extract_load_task

Calls load_and_clean_transactions() from scripts/load_and_clean.py.

Reads data/raw/transactions.csv.

Splits the Items column by comma, strips spaces.

Saves a cleaned list of transactions as JSON:

data/processed/cleaned_transactions.json

5.2. apriori_task

Calls run_apriori() from scripts/apriori_algo.py.

Loads cleaned_transactions.json.

Runs a manual Apriori implementation that:

Generates candidate itemsets.

Applies Apriori pruning.

Computes support.

Generates association rules with support, confidence, lift.

Writes:

results/frequent_itemsets.csv

results/association_rules.csv

5.3. report_task

Calls generate_daily_report() from scripts/generate_report.py.

Reads the itemsets and rules CSVs.

Produces a markdown report:

results/daily_report.md

Includes:

Top 10 single items by support.

Top 10 rules ordered by confidence.

