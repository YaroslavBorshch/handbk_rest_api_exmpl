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

if [ "$1" != "--force" ] && [ "$1" != "-f" ]; then
    read -p "This will delete all data. Continue? (yes/no): " -r
    if [[ ! $REPLY =~ ^[Yy][Ee][Ss]$ ]]; then
        echo "Cancelled"
        exit 0
    fi
fi

echo "Downgrading database..."
alembic downgrade base

echo "Running migrations..."
alembic upgrade head

echo "Loading seed data..."
psql "$DB_URI" -f scripts/seed_data.sql

echo "Done"

