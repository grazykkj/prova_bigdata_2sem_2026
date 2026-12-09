#!/bin/bash
set -euo pipefail

if [ "$#" -ne 3 ]; then
    echo "Uso: ./athena_query.sh <database> <s3-resultados> <sql>"
    exit 1
fi

DATABASE="$1"
OUTPUT="$2"
SQL="$3"

QUERY_ID=$(aws athena start-query-execution \
    --query-string "$SQL" \
    --query-execution-context "Database=$DATABASE" \
    --result-configuration "OutputLocation=$OUTPUT" \
    --query 'QueryExecutionId' \
    --output text)

echo "Consulta iniciada: $QUERY_ID"

while true; do
    STATUS=$(aws athena get-query-execution \
        --query-execution-id "$QUERY_ID" \
        --query 'QueryExecution.Status.State' \
        --output text)

    echo "Status: $STATUS"

    case "$STATUS" in
        SUCCEEDED)
            break
            ;;
        FAILED|CANCELLED)
            echo "Consulta falhou."
            aws athena get-query-execution \
                --query-execution-id "$QUERY_ID"
            exit 1
            ;;
        *)
            sleep 5
            ;;
    esac
done

aws athena get-query-results \
    --query-execution-id "$QUERY_ID"
