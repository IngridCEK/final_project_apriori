# scripts/apriori_algo.py

import os
import json
import csv
from itertools import combinations
from collections import defaultdict

# ====== RUTAS BASE ======
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
PROCESSED_DIR = os.path.join(DATA_DIR, "processed")
RESULTS_DIR = os.path.join(BASE_DIR, "results")

os.makedirs(RESULTS_DIR, exist_ok=True)

print(f"[DEBUG] BASE_DIR = {BASE_DIR}")
print(f"[DEBUG] PROCESSED_DIR = {PROCESSED_DIR}")
print(f"[DEBUG] RESULTS_DIR = {RESULTS_DIR}")


# ====== FUNCIONES AUXILIARES DE APRIORI ======

def _get_candidate_itemsets(prev_frequent_itemsets, k):
    """
    Genera candidatos de tamaño k a partir de los itemsets frecuentes de tamaño k-1.
    (Join + Prune step de Apriori)
    """
    prev_itemsets_list = list(prev_frequent_itemsets.keys())
    candidates = set()

    for i in range(len(prev_itemsets_list)):
        for j in range(i + 1, len(prev_itemsets_list)):
            l1 = sorted(list(prev_itemsets_list[i]))
            l2 = sorted(list(prev_itemsets_list[j]))
            # Si comparten los primeros k-2 elementos, se pueden unir
            if l1[:k-2] == l2[:k-2]:
                candidate = frozenset(prev_itemsets_list[i] | prev_itemsets_list[j])

                # PRUNE: todos los (k-1)-subconjuntos del candidato deben ser frecuentes
                all_subsets_frequent = True
                for subset in combinations(candidate, k-1):
                    if frozenset(subset) not in prev_frequent_itemsets:
                        all_subsets_frequent = False
                        break

                if all_subsets_frequent:
                    candidates.add(candidate)
    return candidates


def _calculate_support(transactions, itemsets):
    """
    Calcula el soporte de cada itemset en la lista de transacciones.
    Devuelve un dict {itemset (frozenset): support_float}
    """
    transaction_count = len(transactions)
    counts = defaultdict(int)

    for t in transactions:
        t_set = set(t)
        for itemset in itemsets:
            if itemset.issubset(t_set):
                counts[itemset] += 1

    supports = {
        itemset: count / transaction_count
        for itemset, count in counts.items()
    }
    return supports


# ====== APRIORI PRINCIPAL ======

def run_apriori(
    min_support=0.2,
    min_confidence=0.6,
    min_lift=1.0,
    cleaned_filename="cleaned_transactions.json",
    itemsets_out="frequent_itemsets.csv",
    rules_out="association_rules.csv",
):
    """
    Lee las transacciones limpias, ejecuta Apriori, guarda:
      - results/frequent_itemsets.csv
      - results/association_rules.csv
    """
    print("[DEBUG] Empezando run_apriori...")

    # 1) Leer transacciones limpias
    cleaned_path = os.path.join(PROCESSED_DIR, cleaned_filename)
    print(f"[DEBUG] cleaned_path = {cleaned_path}")

    if not os.path.exists(cleaned_path):
        raise FileNotFoundError(f"No encuentro {cleaned_path}")

    with open(cleaned_path, "r", encoding="utf-8") as f:
        transactions = json.load(f)

    n_transactions = len(transactions)
    print(f"[DEBUG] Número de transacciones = {n_transactions}")
    if n_transactions == 0:
        raise ValueError("No hay transacciones en el archivo limpio.")

    # 2) Itemsets de tamaño 1
    item_counts = defaultdict(int)
    for t in transactions:
        for item in set(t):
            item_counts[frozenset([item])] += 1

    L1 = {
        itemset: count / n_transactions
        for itemset, count in item_counts.items()
        if (count / n_transactions) >= min_support
    }

    print(f"[DEBUG] Itemsets frecuentes de tamaño 1: {len(L1)}")

    all_frequent_itemsets = dict(L1)
    current_frequent_itemsets = L1
    k = 2

    # 3) Expandir a tamaños k=2,3,... mientras siga habiendo itemsets frecuentes
    while current_frequent_itemsets:
        print(f"[DEBUG] Generando candidatos de tamaño k={k}")
        candidates_k = _get_candidate_itemsets(current_frequent_itemsets, k)
        print(f"[DEBUG] Candidatos generados: {len(candidates_k)}")
        supports_k = _calculate_support(transactions, candidates_k)

        current_frequent_itemsets = {
            itemset: support
            for itemset, support in supports_k.items()
            if support >= min_support
        }

        print(f"[DEBUG] Itemsets frecuentes de tamaño {k}: {len(current_frequent_itemsets)}")

        all_frequent_itemsets.update(current_frequent_itemsets)
        k += 1

    print(f"[DEBUG] Total itemsets frecuentes encontrados: {len(all_frequent_itemsets)}")

    # 4) Guardar itemsets frecuentes en CSV
    itemsets_path = os.path.join(RESULTS_DIR, itemsets_out)
    with open(itemsets_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["items", "support"])
        for itemset, sup in all_frequent_itemsets.items():
            writer.writerow([";".join(sorted(itemset)), sup])

    print(f"✅ Saved frequent itemsets to {itemsets_path}")

    # 5) Generar reglas de asociación
    def support(itemset):
        return all_frequent_itemsets.get(itemset, 0.0)

    rules = []

    for itemset, sup_xy in all_frequent_itemsets.items():
        if len(itemset) < 2:
            continue  # no se puede hacer regla con un solo ítem

        items = list(itemset)
        for r in range(1, len(items)):
            for antecedent_tuple in combinations(items, r):
                antecedent = frozenset(antecedent_tuple)
                consequent = itemset - antecedent
                if not consequent:
                    continue

                sup_x = support(antecedent)
                sup_y = support(consequent)
                if sup_x == 0 or sup_y == 0:
                    continue

                confidence = sup_xy / sup_x
                lift = confidence / sup_y

                if confidence >= min_confidence and lift >= min_lift:
                    rules.append(
                        (antecedent, consequent, sup_xy, confidence, lift)
                    )

    print(f"[DEBUG] Número de reglas generadas = {len(rules)}")

    # 6) Guardar reglas en CSV
    rules_path = os.path.join(RESULTS_DIR, rules_out)
    with open(rules_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["antecedent", "consequent", "support", "confidence", "lift"])
        for antecedent, consequent, sup_xy, confidence, lift in rules:
            writer.writerow([
                ";".join(sorted(antecedent)),
                ";".join(sorted(consequent)),
                sup_xy,
                confidence,
                lift,
            ])

    print(f"Saved association rules to {rules_path}")


if __name__ == "__main__":
    # Prueba rápida local
    run_apriori()
