from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context
import sys
import os

# Add src to Python path - using absolute path
current_dir = os.path.dirname(os.path.abspath(__file__))
# Go up three levels: from alembic -> Pythonapi.Api -> services -> src
src_path = os.path.dirname(os.path.dirname(os.path.dirname(current_dir)))
sys.path.insert(0, src_path)

# Load .env (if present) and read DATABASE_URL from the environment
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:CHANGE_ME@localhost:5432/pythonapi")

# Import SQLAlchemy models from Domain entities
try:
    from Core.Domain.authentication_entities.user import User
    from Core.Domain.authentication_entities.role import Role
    from Core.Domain.authentication_entities.customer import Customer
    from Core.Domain.authentication_entities.action import Action
    from Core.Domain.authentication_entities.rule import Rule
    from Core.Domain.authentication_entities.rule_action import RuleAction
    from Core.Domain.authentication_entities.setting import Setting
    print("✅ All entities imported successfully")
except ImportError as e:
    print(f"❌ Error importing entities: {e}")
    # Fallback to just User entity
    try:
        from Core.Domain.authentication_entities.user import User
        print("⚠️ Using only User entity as fallback")
    except ImportError as e2:
        print(f"❌ Even User import failed: {e2}")
        # Create minimal metadata
        from sqlalchemy.schema import MetaData
        target_metadata = MetaData()
        exit(1)

# Configure sqlalchemy.url from our config
config = context.config
config.set_main_option('sqlalchemy.url', DATABASE_URL)

# Interpret config file for Python logging.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Use the first entity's metadata (they all share the same Base)
target_metadata = User.metadata

def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
