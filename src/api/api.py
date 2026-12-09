import argparse
import csv
import json
from decimal import Decimal
from pathlib import Path

from flask import Flask, jsonify


def read_csv(path):
    with open(path, "r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def create_app(input_dir):
    input_dir = Path(input_dir)

    # Verifica os arquivos obrigatórios.
    required_files = [
        "revenue_by_category.csv",
        "top_categories.csv",
        "dashboard_dataset.csv",
        "pipeline_summary.json"
    ]

    for filename in required_files:
        if not (input_dir / filename).is_file():
            raise FileNotFoundError(
                f"Arquivo obrigatório não encontrado: {filename}"
            )

    app = Flask(__name__)

    # JSON em UTF-8 e com as chaves ordenadas.
    app.json.ensure_ascii = False
    app.json.sort_keys = True

    # Carrega os dados na inicialização.
    revenue_rows = read_csv(
        input_dir / "revenue_by_category.csv"
    )

    top_rows = read_csv(
        input_dir / "dashboard_dataset.csv"
    )

    with open(
        input_dir / "pipeline_summary.json",
        "r",
        encoding="utf-8"
    ) as file:
        summary = json.load(file)

    # Prepara a receita por categoria.
    revenue_by_category = []

    for row in revenue_rows:
        revenue_by_category.append({
            "category": row["category"],
            "revenue": f'{Decimal(row["revenue"]):.2f}'
        })

    revenue_by_category.sort(
        key=lambda row: row["category"]
    )

    # Prepara o ranking para consulta.
    top_categories = []

    for row in top_rows:
        top_categories.append({
            "category": row["category"],
            "revenue": f'{Decimal(row["revenue"]):.2f}',
            "rank": int(row["rank"]),
            "pct_share": f'{Decimal(row["pct_share"]):.2f}'
        })

    top_categories.sort(
        key=lambda row: row["rank"]
    )

    # Endpoint de saúde.
    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok"})

    # Lista a receita de todas as categorias.
    @app.route("/receita-por-categoria", methods=["GET"])
    def list_revenue():
        return jsonify(revenue_by_category)

    # Consulta a receita de uma categoria específica.
    @app.route(
        "/receita-por-categoria/<categoria>",
        methods=["GET"]
    )
    def get_category_revenue(categoria):
        for row in revenue_by_category:
            if row["category"] == categoria:
                return jsonify(row)

        return jsonify({
            "erro": f"Categoria não encontrada: {categoria}"
        }), 404

    # Lista as categorias do dashboard.
    @app.route("/top-categorias", methods=["GET"])
    def list_top_categories():
        return jsonify(top_categories)

    # Retorna o resumo do pipeline.
    @app.route("/resumo", methods=["GET"])
    def get_summary():
        return jsonify(summary)

    # Resposta JSON para caminhos inexistentes.
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "erro": "Caminho não encontrado"
        }), 404

    # Resposta JSON para métodos não permitidos.
    @app.errorhandler(405)
    def method_not_allowed(error):
        return jsonify({
            "erro": "Método não permitido"
        }), 405

    return app


def main():
    parser = argparse.ArgumentParser(
        description="API de consulta da MercadoFacil."
    )

    parser.add_argument("--input", required=True)
    parser.add_argument("--port", type=int, default=8000)

    args = parser.parse_args()

    if not 1 <= args.port <= 65535:
        parser.error("A porta deve estar entre 1 e 65535.")

    app = create_app(args.input)

    # Servidor HTTP acessível e preparado para requisições concorrentes.
    app.run(
        host="0.0.0.0",
        port=args.port,
        threaded=True
    )


if __name__ == "__main__":
    main()
