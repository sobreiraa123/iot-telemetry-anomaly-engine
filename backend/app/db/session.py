from collections.abc import Generator
from contextlib import contextmanager
from psycopg_pool import ConnectionPool


class DatabaseManager:
    def __init__(self, database_url: str, min_size: int = 1, max_size: int = 10) -> None:
        self._pool = ConnectionPool(
            conninfo=database_url,
            min_size=min_size,
            max_size=max_size,
            open=False,
        )

    def open(self) -> None:
        self._pool.open()
        self._pool.wait()

    def close(self) -> None:
        self._pool.close()

    @contextmanager
    def connection(self) -> Generator:
        with self._pool.connection() as conn:
            try:
                yield conn
                conn.commit()
            except Exception:
                conn.rollback()
                raise
