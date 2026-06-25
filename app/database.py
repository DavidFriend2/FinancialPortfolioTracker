""" Database session manager """

import os

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg_async://portfolio_tracker_db_user:cs4604@localhost:5432/portfolio_tracker",
)
# Set SQL_ECHO=true in the environment to log all generated SQL statements
_sql_echo = os.getenv("SQL_ECHO", "false").lower() == "true"
engine = create_async_engine(DATABASE_URL, echo=_sql_echo)
AsyncSessionLocal = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)


# Returns an async database session
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
