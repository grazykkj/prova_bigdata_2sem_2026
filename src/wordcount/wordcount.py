

import argparse
import csv
import os

from pyspark import SparkConf, SparkContext


def wordcount(input_path, output_path):
    """Executa WordCount usando MapReduce com Spark RDD."""

    conf = (
        SparkConf()
        .setAppName("MercadoFacil-WordCount")
        .setMaster("local[*]")
        .set("spark.ui.enabled", "false")
    )

    sc = SparkContext.getOrCreate(conf=conf)
    sc.setLogLevel("ERROR")

    try:
        # MAP: transforma cada palavra em (palavra, 1)
        mapped = sc.textFile(input_path).flatMap(
            lambda line: [(word, 1) for word in line.split()]
        )

        # SHUFFLE + REDUCE: agrupa e soma as ocorrências
        reduced = mapped.reduceByKey(
            lambda a, b: a + b
        )

        # SORT: quantidade decrescente e palavra crescente
        ordered = reduced.sortBy(
            lambda item: (-item[1], item[0])
        )

        result = ordered.collect()

    finally:
        sc.stop()

    os.makedirs(
        os.path.dirname(os.path.abspath(output_path)),
        exist_ok=True
    )

    with open(output_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["word", "count"])
        writer.writerows(result)


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    wordcount(args.input, args.output)


if __name__ == "__main__":
    main()

