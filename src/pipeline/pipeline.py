import argparse
import csv
import json
import os
import subprocess
import sys
import tempfile

from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[2]


def run_stage(module, input_path, output_path):
    """Executa um estágio existente como um processo independente."""
    command = [
        sys.executable,
        "-m",
        module,
        "--input",
        str(input_path),
        "--output",
        str(output_path)
    ]

    subprocess.run(
        command,
        cwd=ROOT_DIR,
        check=True
    )


def read_csv(path):
    with open(path, "r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def execute_pipeline(input_dir, output_path):
    input_dir = Path(input_dir)

    # Confere a existência dos arquivos necessários.
    required_files = [
        "events.jsonl",
        "products.json",
        "events.parquet",
        "products.parquet",
        "features.parquet",
        "reviews.jsonl"
    ]

    for filename in required_files:
        if not (input_dir / filename).is_file():
            raise FileNotFoundError(
                f"Arquivo obrigatório não encontrado: {filename}"
            )

    # Diretório temporário para armazenar os resultados intermediários.
    with tempfile.TemporaryDirectory() as temp_dir:
        temp = Path(temp_dir)

        # 1. Streaming: contagem de eventos.
        event_counts_path = temp / "event_counts.csv"

        run_stage(
            "src.stream.stream",
            input_dir / "events.jsonl",
            event_counts_path
        )

        event_counts = {
            row["event_type"]: int(row["count"])
            for row in read_csv(event_counts_path)
        }

        # 2. NoSQL: quantidade de produtos por categoria.
        products_path = temp / "catalog_query.json"

        run_stage(
            "src.nosql.nosql",
            input_dir / "products.json",
            products_path
        )

        with open(products_path, "r", encoding="utf-8") as file:
            products_by_category = json.load(file)

        # 3. RDD: receita por usuário.
        revenue_by_user_path = temp / "revenue_by_user.csv"

        run_stage(
            "src.rdd.rdd",
            input_dir / "events.jsonl",
            revenue_by_user_path
        )

        revenue_by_user = read_csv(revenue_by_user_path)
        users_with_revenue = len(revenue_by_user)

        # 4. SQL: receita por categoria.
        revenue_by_category_path = temp / "revenue_by_category.csv"

        run_stage(
            "src.sql.sql",
            input_dir,
            revenue_by_category_path
        )

        # 5. ML: treinamento e avaliação.
        ml_metrics_path = temp / "ml_metrics.json"

        run_stage(
            "src.ml.ml",
            input_dir / "features.parquet",
            ml_metrics_path
        )

        with open(ml_metrics_path, "r", encoding="utf-8") as file:
            ml_metrics = json.load(file)

        # 6. NLP: análise de sentimentos.
        sentiment_path = temp / "sentiment.csv"

        run_stage(
            "src.nlp.nlp",
            input_dir / "reviews.jsonl",
            sentiment_path
        )

        sentiment_rows = read_csv(sentiment_path)

        sentiment_counts = {
            "neg": 0,
            "neu": 0,
            "pos": 0
        }

        for row in sentiment_rows:
            sentiment_counts[row["sentiment"]] += 1

        # 7. DW: ranking das categorias.
        top_categories_path = temp / "top_categories.csv"

        run_stage(
            "src.dw.dw",
            revenue_by_category_path,
            top_categories_path
        )

        top_categories = read_csv(top_categories_path)

        ranked_categories = [
            row["category"]
            for row in top_categories
        ]

        top_category = (
            top_categories[0]["category"]
            if top_categories
            else None
        )

        # Monta o resumo com exatamente as sete chaves exigidas.
        summary = {
            "event_counts": event_counts,
            "products_por_categoria": products_by_category,
            "usuarios_com_receita": users_with_revenue,
            "categorias_ranqueadas": ranked_categories,
            "top_category": top_category,
            "ml_accuracy": ml_metrics["accuracy"],
            "sentiment_counts": sentiment_counts
        }

        # Cria o diretório de saída.
        os.makedirs(
            os.path.dirname(os.path.abspath(output_path)),
            exist_ok=True
        )

        # Grava o resumo em JSON com chaves ordenadas.
        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(
                summary,
                file,
                ensure_ascii=False,
                sort_keys=True,
                indent=4
            )


def main():
    parser = argparse.ArgumentParser(
        description="Pipeline integrado da plataforma MercadoFacil."
    )

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    execute_pipeline(args.input, args.output)


if __name__ == "__main__":
    main()
