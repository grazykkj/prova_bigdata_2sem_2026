import argparse
import csv
import os


def create_dashboard_dataset(input_path, output_path):
    categories = []

    # Lê as categorias e suas receitas.
    with open(input_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            categories.append({
                "category": row["category"],
                "revenue": float(row["revenue"]),
                "rank": int(row["rank"])
            })

    # Calcula a soma das receitas do arquivo de entrada.
    total_revenue = sum(
        category["revenue"] for category in categories
    )

    # Ordena pelo ranking crescente.
    categories.sort(key=lambda row: row["rank"])

    # Cria o diretório de saída.
    os.makedirs(
        os.path.dirname(os.path.abspath(output_path)),
        exist_ok=True
    )

    # Grava o conjunto de dados para o dashboard.
    with open(output_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "category",
            "revenue",
            "rank",
            "pct_share"
        ])

        for category in categories:
            if total_revenue == 0:
                pct_share = 0.0
            else:
                pct_share = (
                    category["revenue"] / total_revenue
                ) * 100

            writer.writerow([
                category["category"],
                f'{category["revenue"]:.2f}',
                category["rank"],
                f"{pct_share:.2f}"
            ])


def main():
    parser = argparse.ArgumentParser(
        description="Geração do conjunto de dados para dashboard."
    )

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    create_dashboard_dataset(args.input, args.output)


if __name__ == "__main__":
    main()
