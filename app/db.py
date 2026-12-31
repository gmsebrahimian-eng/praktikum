from sqlalchemy.ext.asyncio  import async_sessionmaker, create_async_engine

DATABASE_URL= "postgresql+asyncpg://notes:notes@127.0.0.1:5432/notes"

engine = create_async_engine(DATABASE_URL)
SessionLocal = async_sessionmaker(engine)


async def dispose_engine() -> None:
    """Close all pooled connections. Call once when the application shuts down."""
    await engine.dispose()