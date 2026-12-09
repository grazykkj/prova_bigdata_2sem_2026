
import argparse
import json
import os
from collections import defaultdict


def parse_catalog(data):
    """Normaliza os produtos e mantém a ordem dos campos."""
    if isinstance(data, str):
        data = json.loads(data)

    catalog = []

    for product in data:
        catalog.append({
            "product_id": int(product["product_id"]),
            "category": product["category"],
            "brand": product["brand"],
            "price": float(product["price"]),
            "title": product["title"]
        })

    return catalog


def print_catalog(catalog):
    """Converte o catálogo normalizado para JSON."""
    return json.dumps(
        catalog,
        ensure_ascii=False,
        indent=2
    )


def count_by_category(catalog):
    """Conta produtos por categoria."""
    counts = defaultdict(int)

    for product in catalog:
        counts[product["category"]] += 1

    return dict(sorted(counts.items()))


def nosql(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    catalog = parse_catalog(data)

    # Consulta/agregação sobre o modelo de catálogo.
    result = count_by_category(catalog)

    os.makedirs(
        os.path.dirname(os.path.abspath(output_path)),
        exist_ok=True
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            result,
            file,
            ensure_ascii=False,
            indent=2
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    nosql(args.input, args.output)


if __name__ == "__main__":
    main()
