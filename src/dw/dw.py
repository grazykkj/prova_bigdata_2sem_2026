import argparse
import csv
import os


def rank_categories(input_path, output_path):
    categories = []

    # Lê a receita por categoria.
    with open(input_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            categories.append({
                "category": row["category"],
                "revenue": float(row["revenue"])
            })

    # Ordena pela receita decrescente e categoria crescente.
    categories.sort(
        key=lambda row: (-row["revenue"], row["category"])
    )

    # Seleciona as cinco categorias de maior receita.
    top_categories = categories[:5]

    # Cria o diretório de saída.
    os.makedirs(
        os.path.dirname(os.path.abspath(output_path)),
        exist_ok=True
    )

    # Grava o ranking.
    with open(output_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["category", "revenue", "rank"])

        for rank, category in enumerate(top_categories, start=1):
            writer.writerow([
                category["category"],
                f'{category["revenue"]:.2f}',
                rank
            ])


def main():
    parser = argparse.ArgumentParser(
        description="Ranking das categorias por receita."
    )

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    rank_categories(args.input, args.output)


if __name__ == "__main__":
    main()
