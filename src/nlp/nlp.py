import argparse
import csv
import json
import os


# Vocabulário positivo fornecido pelo enunciado.
POSITIVE_WORDS = {
    "excelente", "adorei", "recomendo", "otima", "rapida",
    "satisfeito", "perfeito", "funcionou", "bem", "gostei",
    "muito", "bastante", "super", "qualidade"
}

# Vocabulário negativo fornecido pelo enunciado.
NEGATIVE_WORDS = {
    "pessimo", "quebrou", "nao", "ruim", "defeito",
    "horrivel", "decepcionado", "fraco", "perda"
}


def analyze_sentiment(input_path, output_path):
    results = []

    # Lê as avaliações no formato JSONL.
    with open(input_path, "r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue

            review = json.loads(line)

            review_id = review["review_id"]
            tokens = review["text"].split()

            # Normaliza os tokens para comparação com o léxico.
            normalized_tokens = [token.lower() for token in tokens]

            positive_count = sum(
                token in POSITIVE_WORDS
                for token in normalized_tokens
            )

            negative_count = sum(
                token in NEGATIVE_WORDS
                for token in normalized_tokens
            )

            # Determina o sentimento.
            if positive_count > negative_count:
                sentiment = "pos"
            elif negative_count > positive_count:
                sentiment = "neg"
            else:
                sentiment = "neu"

            results.append({
                "review_id": review_id,
                "tokens": len(tokens),
                "sentiment": sentiment
            })

    # Ordena pelo review_id.
    results.sort(
    key=lambda row: (
        0, int(row["review_id"])
    ) if str(row["review_id"]).isdigit()
    else (1, str(row["review_id"]))
)

    # Cria o diretório de saída.
    os.makedirs(
        os.path.dirname(os.path.abspath(output_path)),
        exist_ok=True
    )

    # Grava o resultado em CSV.
    with open(output_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["review_id", "tokens", "sentiment"])

        for row in results:
            writer.writerow([
                row["review_id"],
                row["tokens"],
                row["sentiment"]
            ])


def main():
    parser = argparse.ArgumentParser(
        description="Análise de sentimentos das avaliações."
    )

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    analyze_sentiment(args.input, args.output)


if __name__ == "__main__":
    main()
