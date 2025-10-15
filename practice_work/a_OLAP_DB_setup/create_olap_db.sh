#!/bin/bash
# This script creates a new OLAP database and loads the star schema tables.
# It uses the following environment variables (with defaults):
#   POSTGRES_USER     (default: dwh_user)
#   POSTGRES_PASSWORD (default: dwh_pass)
#   POSTGRES_PORT     (default: 5432)
#   POSTGRES_HOST     (default: pgsql)
#   OLAP_DB           (default: olap_db)
#
# Note: Your .env sets POSTGRES_DB to oltp_db for the OLTP system.
#       OLAP_DB is used for the analytical database.
#
# The script assumes that the file create_olap_db.sql (the OLAP schema)
# is located in the same directory as this script.

# Set defaults from environment variables if not already set.
POSTGRES_HOST=${POSTGRES_HOST:-pgsql}
POSTGRES_PORT=${POSTGRES_PORT:-5432}
POSTGRES_USER=${POSTGRES_USER:-dwh_user}
POSTGRES_PASSWORD=${POSTGRES_PASSWORD:-dwh_pass}
OLAP_DB=${OLAP_DB:-olap_db}

# Define the maintenance database (which should always exist)
MAINT_DB=postgres

# Determine the path of the SQL schema file, assumed to be in the same directory as this script.
SQL_FILE="$(dirname "$0")/create_olap_db.sql"

if [ ! -f "$SQL_FILE" ]; then
  echo "Error: SQL file '$SQL_FILE' not found."
  exit 1
fi

# Export the password so that psql doesn't prompt for it.
export PGPASSWORD="${POSTGRES_PASSWORD}"

echo "Connecting to ${POSTGRES_HOST}:${POSTGRES_PORT} as ${POSTGRES_USER} using maintenance database '${MAINT_DB}'."
echo "Dropping any existing OLAP database named '${OLAP_DB}' (if exists)..."
psql -h "$POSTGRES_HOST" -p "$POSTGRES_PORT" -U "$POSTGRES_USER" -d "$MAINT_DB" -c "DROP DATABASE IF EXISTS ${OLAP_DB};"
if [ $? -ne 0 ]; then
    echo "Error dropping database ${OLAP_DB}."
    exit 1
fi

echo "Creating new OLAP database '${OLAP_DB}'..."
psql -h "$POSTGRES_HOST" -p "$POSTGRES_PORT" -U "$POSTGRES_USER" -d "$MAINT_DB" -c "CREATE DATABASE ${OLAP_DB};"
if [ $? -ne 0 ]; then
    echo "Error creating database ${OLAP_DB}."
    exit 1
fi

echo "Loading OLAP schema from '${SQL_FILE}' into database '${OLAP_DB}'..."
psql -h "$POSTGRES_HOST" -p "$POSTGRES_PORT" -U "$POSTGRES_USER" -d "${OLAP_DB}" -f "$SQL_FILE"
if [ $? -ne 0 ]; then
    echo "Error loading OLAP schema into database ${OLAP_DB}."
    exit 1
fi

echo "OLAP database '${OLAP_DB}' created and schema loaded successfully."
