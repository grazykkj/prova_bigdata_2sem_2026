#!/bin/bash

set -e

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

if [ $# -lt 1 ]; then
    echo "Uso: ./run.sh <estagio> --input <entrada> --output <saida>"
    exit 1
fi

ESTAGIO="$1"
shift

case "$ESTAGIO" in
    wordcount)
        python -m src.wordcount.wordcount "$@"
        ;;
    stream)
        python -m src.stream.stream "$@"
        ;;
    nosql)
        python -m src.nosql.nosql "$@"
        ;;
    rdd)
        python -m src.rdd.rdd "$@"
        ;;
    sql)
        python -m src.sql.sql "$@"
        ;;
    ml)
        python -m src.ml.ml "$@"
        ;;
    nlp)
        python -m src.nlp.nlp "$@"
        ;;
    dw)
        python -m src.dw.dw "$@"
        ;;
    viz)
        python -m src.viz.viz "$@"
        ;;
    pipeline)
        python -m src.pipeline.pipeline "$@"
        ;;
    api)
        python -m src.api.api "$@"
        ;;
    *)
        echo "Erro: estágio desconhecido: $ESTAGIO"
        exit 1
        ;;
esac
