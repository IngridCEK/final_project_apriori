# Market Basket Analysis with Apriori and Airflow

## 1. Project Overview

This project implements a mini end-to-end data engineering and data mining pipeline orchestrated with Apache Airflow to perform Market Basket Analysis using the Apriori algorithm.

The pipeline simulates a small retail environment where each transaction contains a list of purchased items. The workflow is fully automated to process daily transaction data and generate actionable insights through association rule mining.

## 2. objectives

1. Automate the ingestion and preprocessing of transactional data
2. Apply association rule mining using Apriori
3. Generate frequent itemsets and association rules
4. Produce a daily, human-readable analytical report

## 3. Key Concepts & Technologies


1. Market Basket Analysis
2. Association Rule Mining (Apriori)
3. Data Cleaning & Preprocessing
4. Workflow Orchestration with Apache Airflow
5. Python-based Data Pipelines
6. Dockerized Environment


## 4. Dataset

The dataset is **simulated** and stored in:

- `data/raw/transactions.csv`

Each row represents a single transaction with a list of purchased items:

 TransactionID,Items
1,"Bread,Milk,Butter"
2,"Bread,Milk,Cheese"
3,"Milk,Butter,Cheese"

- `This dataset mimics daily retail transactions commonly used in market basket analysis.`

## 5. Project structure
final_project_apriori/
│
├── dags/
│   ├── __pycache__/
│   └── market_basket_dag.py
│
├── data/
│   ├── processed/
│   │   └── cleaned_transactions.json
│   └── raw/
│       └── transactions.csv
│
├── logs/
│
├── results/
│   ├── association_rules.csv
│   ├── frequent_itemsets.csv
│   └── daily_report.md
│
├── scripts/
│   ├── load_and_clean.py
│   ├── apriori_algo.py
│   └── generate_report.py
│
├── docker-compose.yml
└── README.md


# How to run the proyect 
start airflow: docker compose up
airflow will be avaiable at: http://localhost:8085
Login with username: admin  password: r3q85VyY6rf2Z5Kb

# Trigger the DAG
Once Airflow is running, trigger the DAG market_basket_dag from the UI to execute the full pipeline.

# DAG description
dags/market_basket_dag.py

`The DAG consists of three sequential tasks:`

1. Extract & Load Task

Responsibilities:

Reads raw transaction data from data/raw/transactions.csv
Splits the Items column by commas
Removes extra spaces and normalizes item names
Stores cleaned transactions as a JSON file:  data/processed/cleaned_transactions.json

2. Apriori Task

  Responsibilities:
Loads cleaned transactions
Executes a manual implementation of the Apriori algorithm
  Performs:
Candidate itemset generation
Apriori pruning
Support calculation
Association rule generation (support, confidence, lift)
outputs: 
`results/frequent_itemsets.csv`
`results/association_rules.csv`

3. Reporting Task

Responsibilities:
  Reads the generated itemsets and rules
  Produces a human-readable Markdown report:
`results/daily_report.md`

# Author
Ingrid Jazmin Castillo Ek

