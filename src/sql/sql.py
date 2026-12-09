import argparse
import csv
import os

from pyspark.sql import SparkSession


def revenue_by_category(input_path, output_path):
    spark = (
        SparkSession.builder
        .appName("MercadoFacil-SparkSQL")
        .master("local[*]")
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    try:
        # Leitura dos arquivos Parquet
        events = spark.read.parquet(
            os.path.join(input_path, "events.parquet")
        )

        products = spark.read.parquet(
            os.path.join(input_path, "products.parquet")
        )

        # Registro das tabelas temporárias
        events.createOrReplaceTempView("events")
        products.createOrReplaceTempView("products")

        # Consulta SQL
        query = """
            SELECT
                products.category AS category,
                SUM(events.price) AS revenue
            FROM events
            INNER JOIN products
                ON events.product_id = products.product_id
            WHERE events.event_type = 'purchase'
            GROUP BY products.category
            ORDER BY products.category ASC
        """

        result = spark.sql(query).collect()

    finally:
        spark.stop()

    # Gravação do CSV
    os.makedirs(
        os.path.dirname(os.path.abspath(output_path)),
        exist_ok=True
    )

    with open(output_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["category", "revenue"])

        for row in result:
            writer.writerow([
                row["category"],
                f"{float(row['revenue']):.2f}"
            ])


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    revenue_by_category(args.input, args.output)


if __name__ == "__main__":
    main()
