#!/bin/bash
set -euo pipefail

if [ "$#" -ne 2 ]; then
    echo "Uso: ./upload_data.sh <bucket> <diretorio_dos_dados>"
    exit 1
fi

BUCKET="$1"
DATA_DIR="$2"

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"

if [ ! -d "$DATA_DIR" ]; then
    echo "Diretorio de dados nao encontrado: $DATA_DIR"
    exit 1
fi

echo "Enviando script Glue..."
aws s3 cp \
    "$ROOT_DIR/aws-lab/job/etl_job.py" \
    "s3://${BUCKET}/scripts/etl_job.py"

echo "Enviando dados para Raw..."
aws s3 cp \
    "$DATA_DIR/" \
    "s3://${BUCKET}/raw/" \
    --recursive

echo "Conferindo arquivos enviados..."
aws s3 ls "s3://${BUCKET}/raw/" --recursive --summarize

echo "Upload concluido."
