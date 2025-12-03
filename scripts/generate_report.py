# scripts/generate_report.py

import os
import csv

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
RESULTS_DIR = os.path.join(BASE_DIR, "results")


def generate_daily_report(
    itemsets_file="frequent_itemsets.csv",
    rules_file="association_rules.csv",
    report_file="daily_report.md",
):
    """
    Lee los itemsets frecuentes y las reglas de asociación,
    y genera un reporte en formato Markdown.
    """

    itemsets_path = os.path.join(RESULTS_DIR, itemsets_file)
    rules_path = os.path.join(RESULTS_DIR, rules_file)
    report_path = os.path.join(RESULTS_DIR, report_file)

    # ====== Top ítems individuales por soporte ======
    single_items = []
    with open(itemsets_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            items = row["items"].split(";")
            support = float(row["support"])
            if len(items) == 1:  # solo itemsets de tamaño 1
                single_items.append((items[0], support))

    single_items.sort(key=lambda x: x[1], reverse=True)
    top_single_items = single_items[:10]

    # ====== Top reglas por confianza ======
    rules = []
    with open(rules_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            antecedent = row["antecedent"]
            consequent = row["consequent"]
            support = float(row["support"])
            confidence = float(row["confidence"])
            lift = float(row["lift"])
            rules.append((antecedent, consequent, support, confidence, lift))

    rules.sort(key=lambda x: x[3], reverse=True)  # ordenar por confianza
    top_rules = rules[:10]

    # ====== Escribir reporte ======
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("# Daily Market Basket Report\n\n")

        f.write("## Top 10 single items by support\n\n")
        for item, sup in top_single_items:
            f.write(f"- **{item}**: support = {sup:.3f}\n")

        f.write("\n## Top 10 association rules by confidence\n\n")
        for antecedent, consequent, sup, conf, lift in top_rules:
            f.write(
                f"- **{antecedent} → {consequent}** | "
                f"support = {sup:.3f}, confidence = {conf:.3f}, lift = {lift:.3f}\n"
            )

    print(f" Saved daily report to {report_path}")


if __name__ == "__main__":
    # prueba rápida
    generate_daily_report()
