import argparse
import json
import os

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


def train_model(input_path, output_path):
    # Lê o arquivo Parquet.
    data = pd.read_parquet(input_path)

    # Define as features na ordem exigida pela prova.
    features = [
        "price",
        "price_ratio",
        "user_bucket"
    ]

    # Define as variáveis de entrada e o rótulo.
    X = data[features]
    y = data["converteu"]

    # Divide os dados em treinamento e teste.
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.3,
        random_state=42,
        shuffle=True
    )

    # Cria e treina a árvore de decisão.
    model = DecisionTreeClassifier(random_state=42)
    model.fit(X_train, y_train)

    # Realiza as previsões.
    predictions = model.predict(X_test)

    # Calcula a acurácia.
    accuracy = round(accuracy_score(y_test, predictions), 4)

    # Cria o diretório de saída, se necessário.
    output_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(output_dir, exist_ok=True)

    # Grava o resultado em JSON.
    result = {
        "accuracy": accuracy
    }

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            result,
            file,
            ensure_ascii=False,
            sort_keys=True,
            indent=4
        )


def main():
    parser = argparse.ArgumentParser(
        description="Treinamento de modelo de Machine Learning."
    )

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    train_model(args.input, args.output)


if __name__ == "__main__":
    main()
