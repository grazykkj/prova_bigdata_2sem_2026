
import argparse
import csv
import json
import os

from pyspark import SparkConf, SparkContext


def revenue_by_user(input_path, output_path):
    conf = (
        SparkConf()
        .setAppName("MercadoFacil-RDD")
        .setMaster("local[*]")
        .set("spark.ui.enabled", "false")
    )

    sc = SparkContext.getOrCreate(conf=conf)
    sc.setLogLevel("ERROR")

    try:
        events = sc.textFile(input_path)

        # Lê os eventos JSON.
        parsed = events.map(lambda line: json.loads(line))

        # Mantém somente eventos de compra.
        purchases = parsed.filter(
            lambda event: event["event_type"] == "purchase"
        )

        # Cria pares (user_id, price).
        user_prices = purchases.map(
            lambda event: (int(event["user_id"]), float(event["price"]))
        )

        # Soma a receita por usuário.
        totals = user_prices.reduceByKey(
            lambda a, b: a + b
        )

        # Ordena numericamente pelo user_id.
        ordered = totals.sortByKey()

        # Ação: coleta os resultados.
        result = ordered.collect()

    finally:
        sc.stop()

    os.makedirs(
        os.path.dirname(os.path.abspath(output_path)),
        exist_ok=True
    )

    with open(output_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["user_id", "revenue"])

        for user_id, revenue in result:
            writer.writerow([user_id, f"{revenue:.2f}"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    revenue_by_user(args.input, args.output)


if __name__ == "__main__":
    main()
