import asyncio

from dotenv import dotenv_values
from sqlalchemy import text
from sqlalchemy.engine import make_url
from sqlalchemy.ext.asyncio import create_async_engine


async def main():
    url = make_url(dotenv_values(".env")["DATABASE_URL"])
    query = dict(url.query)

    query.pop("sslmode", None)
    query.pop("channel_binding", None)
    query["ssl"] = "require"

    url = url.set(
        drivername="postgresql+asyncpg",
        query=query,
    )

    engine = create_async_engine(url)

    try:
        async with engine.connect() as conn:
            revision = await conn.execute(text("SELECT version_num FROM alembic_version"))
            print("Revision:", revision.fetchall())

            tables = await conn.execute(
                text("""
                SELECT tablename
                FROM pg_tables
                WHERE schemaname = 'public'
                ORDER BY tablename
            """)
            )

            print("\nDatabase tables:")
            for row in tables:
                print("-", row[0])

    finally:
        await engine.dispose()


asyncio.run(main())
