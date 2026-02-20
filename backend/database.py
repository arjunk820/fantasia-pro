from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from supabase import create_client, Client

from backend.config import settings


# TODO: Create the async engine using settings.database_url
# Hint: create_async_engine(settings.database_url, echo=True)
# echo=True logs SQL queries to console — helpful for debugging, turn off in prod
engine = None

# TODO: Create the async session factory bound to the engine
# Hint: async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
# expire_on_commit=False means objects stay usable after commit (no lazy-load issues)
AsyncSessionLocal = None

# TODO: Create the Supabase client for auth operations
# Hint: create_client(settings.supabase_url, settings.supabase_key)
supabase_client: Client = None


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy models. Every model inherits from this."""
    pass


async def get_db():
    """FastAPI dependency that provides a database session.

    Usage in a route:
        @router.get("/something")
        async def my_route(db: AsyncSession = Depends(get_db)):
            ...

    TODO: Implement this as an async generator:
        1. Create a session using AsyncSessionLocal()
        2. yield it (so the route can use it)
        3. Close it in a finally block (so connections don't leak)
    """
    pass
