#!/bin/bash
# This script prepopulates the PostgreSQL database with CSV data.
# It uses psql to execute COPY commands for each CSV file.
#
# Environment variables:
#   POSTGRES_HOST (default: pgsql)
#   POSTGRES_PORT (default: 5432)
#   POSTGRES_USER (default: dwh_user)
#   POSTGRES_PASSWORD (default: dwh_pass)
#   POSTGRES_DB   (default: oltp_db)
#
# The CSV files are assumed to be located in /workspace/resources/oltp inside the container.

HOST=${POSTGRES_HOST:-pgsql}
PORT=${POSTGRES_PORT:-5432}
USER=${POSTGRES_USER:-dwh_user}
DB=${POSTGRES_DB:-oltp_db}
CSV_DIR="/workspace/resources/oltp"
POSTGRES_PASSWORD=${POSTGRES_PASSWORD:-dwh_pass}

# Export password for psql to use non-interactively
export PGPASSWORD="$POSTGRES_PASSWORD"

echo "Prepopulating database ${DB} on ${HOST}:${PORT} using CSV files from ${CSV_DIR}"

psql -h "$HOST" -p "$PORT" -U "$USER" -d "$DB" <<EOF
\copy store FROM '${CSV_DIR}/store.csv' CSV HEADER;
\copy product FROM '${CSV_DIR}/product.csv' CSV HEADER;
\copy promotion FROM '${CSV_DIR}/promotion.csv' CSV HEADER;
\copy cashier FROM '${CSV_DIR}/cashier.csv' CSV HEADER;
\copy payment_method FROM '${CSV_DIR}/payment_method.csv' CSV HEADER;
\copy retail_sales FROM '${CSV_DIR}/retail_sales.csv' CSV HEADER;
\copy promotion_coverage FROM '${CSV_DIR}/promotion_coverage.csv' CSV HEADER;
\copy warehouse FROM '${CSV_DIR}/warehouse.csv' CSV HEADER;
\copy inventory_transaction_type FROM '${CSV_DIR}/inventory_transaction_type.csv' CSV HEADER;
\copy inventory_transaction FROM '${CSV_DIR}/inventory_transaction.csv' CSV HEADER;
EOF

echo "Prepopulation complete."
