#!/bin/bash
# This script creates a PostgreSQL database (if it doesn't exist) and loads its schema
# from the file /workspace/resources/oltp_schema.sql.
#
# It relies on the following environment variables:
#   POSTGRES_USER     (default: dwh_user)
#   POSTGRES_PASSWORD (default: dwh_pass)
#   POSTGRES_PORT     (default: 5432)
#   POSTGRES_DB       (default: oltp_db)
#   POSTGRES_HOST     (default: pgsql)
#   SCHEMA_FILE       (default: /workspace/resources/oltp_schema.sql)

# Set defaults if not provided
POSTGRES_HOST=${POSTGRES_HOST:-pgsql}
POSTGRES_PORT=${POSTGRES_PORT:-5432}
POSTGRES_USER=${POSTGRES_USER:-dwh_user}
POSTGRES_PASSWORD=${POSTGRES_PASSWORD:-dwh_pass}
POSTGRES_DB=${POSTGRES_DB:-oltp_db}
SCHEMA_FILE=${SCHEMA_FILE:-/workspace/resources/oltp_schema.sql}

# Export password so that psql can use it without prompting
export PGPASSWORD="$POSTGRES_PASSWORD"

echo "Checking if database '${POSTGRES_DB}' exists on ${POSTGRES_HOST}:${POSTGRES_PORT} as user '${POSTGRES_USER}'..."
DB_EXISTS=$(psql -h "$POSTGRES_HOST" -p "$POSTGRES_PORT" -U "$POSTGRES_USER" -d postgres -tAc "SELECT 1 FROM pg_database WHERE datname='${POSTGRES_DB}'")

if [ "$DB_EXISTS" != "1" ]; then
  echo "Database '${POSTGRES_DB}' does not exist. Creating it..."
  psql -h "$POSTGRES_HOST" -p "$POSTGRES_PORT" -U "$POSTGRES_USER" -d postgres -c "CREATE DATABASE ${POSTGRES_DB};"
  if [ $? -ne 0 ]; then
    echo "Error creating database '${POSTGRES_DB}'. Exiting."
    exit 1
  fi
else
  echo "Database '${POSTGRES_DB}' already exists."
fi

echo "Loading schema from '${SCHEMA_FILE}' into database '${POSTGRES_DB}'..."
psql -h "$POSTGRES_HOST" -p "$POSTGRES_PORT" -U "$POSTGRES_USER" -d "${POSTGRES_DB}" -f "${SCHEMA_FILE}"
if [ $? -ne 0 ]; then
  echo "Error loading schema into database '${POSTGRES_DB}'."
  exit 1
fi

echo "Database '${POSTGRES_DB}' has been created and the schema loaded successfully."
