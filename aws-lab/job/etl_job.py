import argparse
import os

from pyspark.sql import SparkSession, functions as F
from pyspark.sql.window import Window


def join_path(base, name):
    return base.rstrip("/") + "/" + name


def process(input_path, output_path):
    builder = SparkSession.builder.appName("MercadoFacil-ETL")

    if not input_path.startswith("s3://"):
        builder = builder.master("local[*]")

    spark = builder.getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")

    try:
        # --------------------------------------------------
        # RAW: leitura dos arquivos originais
        # --------------------------------------------------
        events_path = join_path(input_path, "events.jsonl")
        products_path = join_path(input_path, "products.json")

        events_raw = spark.read.json(events_path)
        products_raw = (
            spark.read
            .option("multiLine", True)
            .json(products_path)
        )

        # --------------------------------------------------
        # SILVER: tipagem dos eventos
        # --------------------------------------------------
        events = events_raw.select(
            F.col("event_id").cast("string").alias("event_id"),
            F.col("user_id").cast("integer").alias("user_id"),
            F.col("product_id").cast("integer").alias("product_id"),
            F.col("event_type").cast("string").alias("event_type"),
            F.col("price").cast("double").alias("price"),
            F.col("ts").cast("long").alias("ts")
        )

        # Identificação determinística de duplicatas.
        window = Window.partitionBy("event_id").orderBy(
            F.col("ts").asc_nulls_last(),
            F.col("user_id").asc_nulls_last(),
            F.col("product_id").asc_nulls_last()
        )

        events = events.withColumn(
            "_row_number",
            F.row_number().over(window)
        )

        # Construção dos motivos de rejeição.
        missing = (
            F.col("event_id").isNull()
            | F.col("user_id").isNull()
            | F.col("product_id").isNull()
            | F.col("event_type").isNull()
            | F.col("ts").isNull()
        )

        invalid_type = ~F.col("event_type").isin(
            "view", "add_to_cart", "purchase"
        )

        invalid_price = (
            F.col("price").isNull()
            | F.isnan("price")
            | (F.col("price") < 0)
        )

        duplicate = (
            F.col("event_id").isNotNull()
            & (F.col("_row_number") > 1)
        )

        events_checked = events.withColumn(
            "rejection_reason",
            F.concat_ws(
                ";",
                F.when(missing, F.lit("campos_obrigatorios_nulos")),
                F.when(invalid_type, F.lit("event_type_invalido")),
                F.when(invalid_price, F.lit("preco_invalido")),
                F.when(duplicate, F.lit("event_id_duplicado"))
            )
        )

        events_silver = events_checked.filter(
            F.col("rejection_reason") == ""
        ).drop("_row_number", "rejection_reason")

        events_quarantine = events_checked.filter(
            F.col("rejection_reason") != ""
        ).drop("_row_number")

        # --------------------------------------------------
        # SILVER: tipagem e validação dos produtos
        # --------------------------------------------------
        products = products_raw.select(
            F.col("product_id").cast("integer").alias("product_id"),
            F.col("category").cast("string").alias("category"),
            F.col("brand").cast("string").alias("brand"),
            F.col("price").cast("double").alias("price"),
            F.col("title").cast("string").alias("title")
        )

        products_checked = products.withColumn(
            "rejection_reason",
            F.concat_ws(
                ";",
                F.when(
                    F.col("product_id").isNull()
                    | F.col("category").isNull()
                    | F.col("brand").isNull()
                    | F.col("title").isNull(),
                    F.lit("campos_obrigatorios_nulos")
                ),
                F.when(
                    F.col("price").isNull()
                    | F.isnan("price")
                    | (F.col("price") < 0),
                    F.lit("preco_invalido")
                )
            )
        )

        products_silver = products_checked.filter(
            F.col("rejection_reason") == ""
        ).drop("rejection_reason")

        products_quarantine = products_checked.filter(
            F.col("rejection_reason") != ""
        )

        # --------------------------------------------------
        # Gravação das camadas SILVER e QUARENTENA
        # --------------------------------------------------
        events_silver.write.mode("overwrite").parquet(
            join_path(output_path, "silver/events")
        )

        products_silver.write.mode("overwrite").parquet(
            join_path(output_path, "silver/products")
        )

        events_quarantine.write.mode("overwrite").parquet(
            join_path(output_path, "quarentena/events")
        )

        products_quarantine.write.mode("overwrite").parquet(
            join_path(output_path, "quarentena/products")
        )

        # --------------------------------------------------
        # GOLD: receita por categoria
        # --------------------------------------------------
        
        revenue_by_category = (
            events_silver
            .filter(F.col("event_type") == "purchase")
            .select("product_id", "price")
            .alias("events")
            .join(
                products_silver.select("product_id", "category").alias("products"),
                F.col("events.product_id") == F.col("products.product_id"),
                "inner"
            )
            .groupBy("category")
            .agg(
                F.round(F.sum("events.price"), 2).alias("revenue")
            )
            .orderBy("category")
        )

        revenue_by_category.write.mode("overwrite").parquet(
            join_path(output_path, "gold/revenue_by_category")
        )

        # --------------------------------------------------
        # GOLD: quantidade de eventos por tipo
        # --------------------------------------------------
        event_counts = (
            events_silver
            .groupBy("event_type")
            .agg(F.count("*").alias("event_count"))
            .orderBy("event_type")
        )

        event_counts.write.mode("overwrite").parquet(
            join_path(output_path, "gold/event_counts")
        )

        print("ETL MercadoFacil concluído!")
        print("Eventos válidos:", events_silver.count())
        print("Eventos em quarentena:", events_quarantine.count())
        print("Produtos válidos:", products_silver.count())
        print("Produtos em quarentena:", products_quarantine.count())

        revenue_by_category.show()
        event_counts.show()

    finally:
        spark.stop()


def main():
    parser = argparse.ArgumentParser(
        description="ETL MercadoFacil - local e AWS Glue"
    )

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args, _ = parser.parse_known_args()

    process(args.input, args.output)


if __name__ == "__main__":
    main()
