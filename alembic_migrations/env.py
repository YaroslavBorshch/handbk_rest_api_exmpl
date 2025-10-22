"""Alembic environment configuration for migrations"""
import sys
from logging.config import fileConfig
from pathlib import Path

from alembic import context
from geoalchemy2 import alembic_helpers
from sqlalchemy import engine_from_config, pool

# Add src to path
sys.path.insert(0, str(Path(__file__).parents[1]))

# Import config to get database URL
from src.core.config.database import DatabaseSettings

# Import metadata from base
from src.db.base import metadata

# Import mapper initializer
from src.core.fastapi.mapper import start_mapper

# Import ALL entities to ensure they're registered in metadata
# User entity

# Building entity (with PostGIS)
from src.persistance.building.entity import BuildingEntity

from src.persistance.tag.entity import TagEntity

from src.persistance.organization.entity import (
    OrganizationEntity,
    OrganizationPhoneEntity,
    organization_tags,
)

# Alembic Config object
config = context.config

# Interpret the config file for Python logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Initialize imperative mappers to register domain models
# This must be called after importing entities
try:
    start_mapper()
except Exception:
    # Mappers already initialized or error - ignore for migrations
    pass

# Set target metadata for autogenerate
target_metadata = metadata


def get_url() -> str:
    """Get database URL from environment settings

    Returns:
        Database URL for SQLAlchemy (using psycopg2 for sync migrations)
    """
    settings = DatabaseSettings()
    # Convert asyncpg URL to psycopg2 for Alembic (sync)
    url = str(settings.database_uri)
    if "asyncpg" in url:
        url = url.replace("+asyncpg", "")
    if "postgresql://" in url and "+psycopg2" not in url:
        url = url.replace("postgresql://", "postgresql+psycopg2://")
    return url


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.
    """
    url = get_url()
    print("WTF")
    print(url)
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        # GeoAlchemy2 helpers for PostGIS support
        include_object=alembic_helpers.include_object,
        process_revision_directives=alembic_helpers.writer,
        render_item=alembic_helpers.render_item,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.
    """
    # Override sqlalchemy.url from config with our settings
    configuration = config.get_section(config.config_ini_section) or {}
    configuration["sqlalchemy.url"] = get_url()

    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            # GeoAlchemy2 helpers for PostGIS support
            include_object=alembic_helpers.include_object,
            process_revision_directives=alembic_helpers.writer,
            render_item=alembic_helpers.render_item,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
