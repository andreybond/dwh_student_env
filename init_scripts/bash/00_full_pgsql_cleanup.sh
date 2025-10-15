#!/bin/bash
# This script drops all non-default PostgreSQL databases except 'postgres'
# It leaves the system templates (template0 and template1) intact.
#
# Ensure that the PostgreSQL client (psql) is installed and that you have the necessary privileges.
#
# Usage:
#   ./delete_all_dbs.sh
#
# Environment variables can be set to override defaults:
#   POSTGRES_HOST (default: pgsql)
#   POSTGRES_PORT (default: 5432)
#   POSTGRES_USER (default: dwh_user)
#   POSTGRES_PASSWORD (default: dwh_pass)

# Set defaults if not already provided
POSTGRES_HOST=${POSTGRES_HOST:-pgsql}
POSTGRES_PORT=${POSTGRES_PORT:-5432}
POSTGRES_USER=${POSTGRES_USER:-dwh_user}
POSTGRES_PASSWORD=${POSTGRES_PASSWORD:-dwh_pass}

# Export the password for psql
export PGPASSWORD="$POSTGRES_PASSWORD"

echo "Connecting to PostgreSQL server at ${POSTGRES_HOST}:${POSTGRES_PORT} as user ${POSTGRES_USER}"

# Retrieve list of all databases excluding 'postgres' and system templates.
databases=$(psql -h "$POSTGRES_HOST" -p "$POSTGRES_PORT" -U "$POSTGRES_USER" -d postgres -Atc "SELECT datname FROM pg_database WHERE datname NOT IN ('postgres', 'template0', 'template1');")

if [ -z "$databases" ]; then
  echo "No databases to drop."
  exit 0
fi

# Loop through each database and drop it.
for db in $databases; do
  echo "Dropping database: $db"
  psql -h "$POSTGRES_HOST" -p "$POSTGRES_PORT" -U "$POSTGRES_USER" -d postgres -c "DROP DATABASE IF EXISTS \"$db\";" || {
    echo "Failed to drop database $db"
  }
done

echo "All non-default databases have been dropped."
