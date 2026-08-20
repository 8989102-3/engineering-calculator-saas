
from sqlalchemy import (
    create_engine,
    text,
)


from sqlalchemy.orm import (
    declarative_base,
    sessionmaker,
)


from backend.database.config import (
    get_database_url,
    is_sqlite,
)


# ============================================================
# SQLALCHEMY DECLARATIVE BASE
# ============================================================
#
# Existing database models depend on this symbol.
#

Base = declarative_base()


# ============================================================
# DATABASE URL
# ============================================================

DATABASE_URL = (
    get_database_url()
)


# ============================================================
# ENGINE OPTIONS
# ============================================================

engine_kwargs = {}


if is_sqlite():

    engine_kwargs[
        "connect_args"
    ] = {

        "check_same_thread":
            False,

    }


# ============================================================
# SQLALCHEMY ENGINE
# ============================================================

engine = create_engine(

    DATABASE_URL,

    pool_pre_ping=True,

    **engine_kwargs,

)


# ============================================================
# SESSION FACTORY
# ============================================================

SessionLocal = sessionmaker(

    autocommit=False,

    autoflush=False,

    bind=engine,

)


# ============================================================
# ENGINE ACCESSOR
# ============================================================

def get_engine():

    return engine


# ============================================================
# DATABASE SESSION DEPENDENCY
# ============================================================

def get_db():

    db = SessionLocal()

    try:

        yield db

    finally:

        db.close()


# ============================================================
# DATABASE CONNECTION CHECK
# ============================================================

def check_database_connection():

    with engine.connect() as connection:

        connection.execute(
            text("SELECT 1")
        )


    return True
