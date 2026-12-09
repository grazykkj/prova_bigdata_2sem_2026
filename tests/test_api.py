
import csv
import json

import pytest

from src.api.api import create_app


@pytest.fixture
def client(tmp_path):
    # Cria os arquivos de entrada temporários.
    files = {
        "revenue_by_category.csv": [
            ["category", "revenue"],
            ["eletronicos", "679.58"],
            ["livros", "885.52"],
            ["moda", "251.16"],
        ],
        "top_categories.csv": [
            ["category", "revenue", "rank"],
            ["livros", "885.52", "1"],
        ],
        "dashboard_dataset.csv": [
            ["category", "revenue", "rank", "pct_share"],
            ["livros", "885.52", "1", "48.76"],
            ["eletronicos", "679.58", "2", "37.42"],
        ],
    }

    for filename, rows in files.items():
        with open(
            tmp_path / filename,
            "w",
            encoding="utf-8",
            newline=""
        ) as file:
            writer = csv.writer(file)
            writer.writerows(rows)

    summary = {
        "event_counts": {
            "purchase": 6,
            "view": 40
        },
        "products_por_categoria": {
            "livros": 3
        },
        "usuarios_com_receita": 6,
        "categorias_ranqueadas": ["livros"],
        "top_category": "livros",
        "ml_accuracy": 0.9444,
        "sentiment_counts": {
            "neg": 10,
            "neu": 3,
            "pos": 2
        }
    }

    with open(
        tmp_path / "pipeline_summary.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(summary, file)

    app = create_app(tmp_path)
    app.config["TESTING"] = True

    return app.test_client()


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_revenue_by_category(client):
    response = client.get("/receita-por-categoria")

    assert response.status_code == 200
    assert response.json == [
        {"category": "eletronicos", "revenue": "679.58"},
        {"category": "livros", "revenue": "885.52"},
        {"category": "moda", "revenue": "251.16"},
    ]


def test_revenue_single_category(client):
    response = client.get("/receita-por-categoria/livros")

    assert response.status_code == 200
    assert response.json == {
        "category": "livros",
        "revenue": "885.52"
    }


def test_category_not_found(client):
    response = client.get(
        "/receita-por-categoria/ferramentas"
    )

    assert response.status_code == 404
    assert response.json == {
        "erro": "Categoria não encontrada: ferramentas"
    }


def test_top_categories(client):
    response = client.get("/top-categorias")

    assert response.status_code == 200
    assert response.json == [
        {
            "category": "livros",
            "revenue": "885.52",
            "rank": 1,
            "pct_share": "48.76"
        },
        {
            "category": "eletronicos",
            "revenue": "679.58",
            "rank": 2,
            "pct_share": "37.42"
        }
    ]


def test_summary(client):
    response = client.get("/resumo")

    assert response.status_code == 200
    assert response.json["top_category"] == "livros"
    assert response.json["ml_accuracy"] == 0.9444


def test_unknown_path(client):
    response = client.get("/caminho-inexistente")

    assert response.status_code == 404
    assert "erro" in response.json


def test_method_not_allowed(client):
    response = client.post("/health")

    assert response.status_code == 405
    assert response.json == {
        "erro": "Método não permitido"
    }
