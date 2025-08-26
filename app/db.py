from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel

from .core.config import settings


engine: AsyncEngine = create_async_engine(settings.DATABASE_URL, echo=False, future=True)

async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def get_session() -> AsyncSession:
    async with async_session() as session:
        yield session


async def init_db() -> None:
    """Create database tables. Call on startup in dev or via migrations in prod."""
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
