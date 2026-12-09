
import csv
from src.wordcount.wordcount import wordcount


def test_wordcount_resultado(tmp_path):
    entrada = tmp_path / "titles.txt"
    saida = tmp_path / "wordcount.csv"

    entrada.write_text(
        "banana maca banana\n"
        "maca uva banana\n",
        encoding="utf-8"
    )

    wordcount(str(entrada), str(saida))

    with open(saida, encoding="utf-8") as file:
        resultado = list(csv.reader(file))

    assert resultado == [
        ["word", "count"],
        ["banana", "3"],
        ["maca", "2"],
        ["uva", "1"],
    ]


def test_wordcount_preserva_maiusculas(tmp_path):
    entrada = tmp_path / "titles.txt"
    saida = tmp_path / "wordcount.csv"

    entrada.write_text(
        "Casa casa CASA\n",
        encoding="utf-8"
    )

    wordcount(str(entrada), str(saida))

    with open(saida, encoding="utf-8") as file:
        resultado = list(csv.reader(file))

    assert resultado == [
        ["word", "count"],
        ["CASA", "1"],
        ["Casa", "1"],
        ["casa", "1"],
    ]


