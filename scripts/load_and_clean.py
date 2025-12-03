# scripts/load_and_clean.py

import os
import pandas as pd
import json

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DIR = os.path.join(DATA_DIR, "processed")

os.makedirs(PROCESSED_DIR, exist_ok=True)

def load_and_clean_transactions(
    raw_filename="transactions.csv",
    cleaned_filename="cleaned_transactions.json"
):
    """
    Lee data/raw/transactions.csv y genera data/processed/cleaned_transactions.json
    con una lista de listas de ítems, lista para Apriori.
    """
    raw_path = os.path.join(RAW_DIR, raw_filename)
    cleaned_path = os.path.join(PROCESSED_DIR, cleaned_filename)

    df = pd.read_csv(raw_path)

    if "Items" not in df.columns:
        raise ValueError("No encuentro la columna 'Items' en el CSV de transacciones.")

    transactions = []
    for row in df["Items"]:
        if isinstance(row, str):
            items = [item.strip() for item in row.split(",") if item.strip()]
            transactions.append(items)

    with open(cleaned_path, "w", encoding="utf-8") as f:
        json.dump(transactions, f, ensure_ascii=False, indent=2)

    print(f"✅ Saved cleaned transactions to {cleaned_path}")


if __name__ == "__main__":
    # prueba rápida local
    load_and_clean_transactions()
