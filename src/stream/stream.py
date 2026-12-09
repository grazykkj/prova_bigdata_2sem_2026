
import argparse
import csv
import os
import shutil
import tempfile
import uuid

from pyspark.sql import SparkSession
from pyspark.sql.types import (
    StructType,
    StructField,
    StringType,
    IntegerType,
    DoubleType,
    LongType,
)


def stream_count(input_path, output_path):
    """Consome eventos como fluxo usando Spark Structured Streaming."""

    schema = StructType([
        StructField("event_id", StringType(), True),
        StructField("user_id", IntegerType(), True),
        StructField("product_id", IntegerType(), True),
        StructField("event_type", StringType(), True),
        StructField("price", DoubleType(), True),
        StructField("ts", LongType(), True),
    ])

    spark = (
        SparkSession.builder
        .appName("MercadoFacil-Streaming")
        .master("local[*]")
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    try:
        # O Spark espera um diretório como origem do fluxo.
        # Criamos uma área temporária contendo o arquivo de entrada.
        with tempfile.TemporaryDirectory() as temp_dir:
            input_dir = os.path.join(temp_dir, "input")
            os.makedirs(input_dir)

            shutil.copy2(
                input_path,
                os.path.join(input_dir, "events.json")
            )

            checkpoint = os.path.join(temp_dir, "checkpoint")
            query_name = "event_counts_" + uuid.uuid4().hex

            # STREAM: leitura contínua de arquivos JSON.
            events = (
                spark.readStream
                .schema(schema)
                .json(input_dir)
            )

            # AGREGAÇÃO: contagem acumulada por tipo de evento.
            counts = (
                events
                .groupBy("event_type")
                .count()
            )

            # Executa o fluxo até consumir todos os arquivos disponíveis.
            query = (
                counts.writeStream
                .format("memory")
                .queryName(query_name)
                .outputMode("complete")
                .option("checkpointLocation", checkpoint)
                .trigger(availableNow=True)
                .start()
            )

            query.awaitTermination()

            result = (
                spark.table(query_name)
                .orderBy("event_type")
                .collect()
            )

        # Grava o resultado em um único CSV.
        os.makedirs(
            os.path.dirname(os.path.abspath(output_path)),
            exist_ok=True
        )

        with open(
            output_path,
            "w",
            encoding="utf-8",
            newline=""
        ) as file:
            writer = csv.writer(file)
            writer.writerow(["event_type", "count"])

            for row in result:
                writer.writerow([row["event_type"], row["count"]])

    finally:
        spark.stop()


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    stream_count(args.input, args.output)


if __name__ == "__main__":
    main()
