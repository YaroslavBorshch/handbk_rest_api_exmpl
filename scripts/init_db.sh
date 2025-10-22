#!/bin/bash
set -e

if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | grep DATABASE_URI | xargs)
fi

if [ -z "$DATABASE_URI" ]; then
    echo "Error: DATABASE_URI not set"
    exit 1
fi

DB_URI=${DATABASE_URI//+asyncpg/}

echo "Checking database connection..."
psql "$DB_URI" -c "SELECT 1" > /dev/null 2>&1 || { echo "Database connection failed"; exit 1; }

echo "Running migrations..."
alembic upgrade head || { echo "Migration failed"; exit 1; }

echo "Loading seed data..."
psql "$DB_URI" -f scripts/seed_data.sql || { echo "Seed data already exists or failed"; exit 1; }

echo "Done"

