#!/bin/bash
set -euo pipefail

if [ "$#" -ne 1 ]; then
    echo "Uso: ./run_glue.sh <nome-do-job>"
    exit 1
fi

JOB_NAME="$1"

echo "Iniciando Glue Job: $JOB_NAME"

RUN_ID=$(aws glue start-job-run \
    --job-name "$JOB_NAME" \
    --query 'JobRunId' \
    --output text)

echo "Execucao iniciada: $RUN_ID"

while true; do
    STATUS=$(aws glue get-job-run \
        --job-name "$JOB_NAME" \
        --run-id "$RUN_ID" \
        --query 'JobRun.JobRunState' \
        --output text)

    echo "Status atual: $STATUS"

    case "$STATUS" in
        SUCCEEDED)
            echo "Glue Job concluido com sucesso!"
            break
            ;;
        FAILED|TIMEOUT|STOPPED|ERROR)
            echo "Falha na execucao: $STATUS"
            aws glue get-job-run \
                --job-name "$JOB_NAME" \
                --run-id "$RUN_ID"
            exit 1
            ;;
        *)
            sleep 30
            ;;
    esac
done
