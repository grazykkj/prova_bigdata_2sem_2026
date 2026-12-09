#!/bin/bash
set -euo pipefail

if [ "$#" -ne 1 ]; then
    echo "Uso: ./destroy.sh <nome-do-bucket>"
    exit 1
fi

BUCKET="$1"

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"

echo "ATENCAO: todos os objetos do bucket serao removidos."
read -r -p "Digite SIM para continuar: " CONFIRM

if [ "$CONFIRM" != "SIM" ]; then
    echo "Operacao cancelada."
    exit 0
fi

echo "Esvaziando bucket..."
aws s3 rm "s3://${BUCKET}/" --recursive

echo "Executando Terraform Destroy..."
cd "$ROOT_DIR/aws-lab/infra"

terraform destroy -auto-approve

echo "Infraestrutura removida."
