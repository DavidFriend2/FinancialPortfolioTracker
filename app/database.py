""" Database session manager """

from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

# Create a database engine and a local async connection
DATABASE_URL = 'postgresql+psycopg://portfolio_tracker_db_user:cs4604@localhost:5432/portfolio_tracker'
engine = create_async_engine(DATABASE_URL)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


# Returns an async database session
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
