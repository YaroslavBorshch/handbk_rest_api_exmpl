#!/bin/bash
set -e

wait_for_db() {
    DB_URI=${DATABASE_URI//+asyncpg/}
    MAX_ATTEMPTS=30
    ATTEMPT=0

    echo "Waiting for database..."
    until psql "$DB_URI" -c "SELECT 1" > /dev/null 2>&1 || [ $ATTEMPT -eq $MAX_ATTEMPTS ]; do
        ATTEMPT=$((ATTEMPT+1))
        echo "Attempt $ATTEMPT/$MAX_ATTEMPTS..."
        sleep 2
    done

    if [ $ATTEMPT -eq $MAX_ATTEMPTS ]; then
        echo "Failed to connect to database"
        exit 1
    fi

    echo "Database connection successful"
}

init_database() {
    if [ "${APPLY_MIGRATIONS:-true}" = "true" ]; then
        echo "Running migrations..."
        alembic upgrade head || {
            echo "Migration failed"
            exit 1
        }
        echo "Migrations applied successfully"
    fi

    if [ "${LOAD_SEED_DATA:-true}" = "true" ]; then
        DB_URI=${DATABASE_URI//+asyncpg/}
        TAGS_COUNT=$(psql "$DB_URI" -t -c "SELECT COUNT(*) FROM tags" 2>/dev/null | xargs || echo "0")

        if [ "$TAGS_COUNT" = "0" ] && [ -f "scripts/seed_data.sql" ]; then
            echo "Loading seed data..."
            psql "$DB_URI" -f scripts/seed_data.sql || {
                echo "Failed to load seed data"
                exit 1
            }
            echo "Seed data loaded successfully"
        else
            echo "Seed data already exists or not needed (tags count: $TAGS_COUNT)"
        fi
    fi
}

echo "Starting application..."
wait_for_db
init_database
echo "Initialization complete, starting server..."
exec "$@"

