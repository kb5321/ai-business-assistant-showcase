"""
Repository Pattern — Public Technical Example

Demonstrates:
- Data access abstraction
- Parameterized SQL
- Transaction management
- Exception-safe resource cleanup
- Dependency injection

This is a standalone educational example.
"""

import sqlite3
from contextlib import closing


class EventRepository:

    def __init__(self, connection_factory):
        self._connection_factory = connection_factory

    def initialize(self):
        with closing(self._connection_factory()) as conn:
            with conn:
                conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS events (
                        id INTEGER PRIMARY KEY,
                        actor TEXT NOT NULL,
                        action TEXT NOT NULL,
                        created_at TEXT DEFAULT CURRENT_TIMESTAMP
                    )
                    """
                )

    def add_event(self, actor: str, action: str):
        with closing(self._connection_factory()) as conn:
            with conn:
                conn.execute(
                    """
                    INSERT INTO events (actor, action)
                    VALUES (?, ?)
                    """,
                    (actor, action)
                )

    def get_recent_events(self, limit: int = 100):
        if not 1 <= limit <= 100:
            raise ValueError("Limit must be between 1 and 100")

        with closing(self._connection_factory()) as conn:
            with closing(conn.execute(
                """
                SELECT id, actor, action, created_at
                FROM events
                ORDER BY created_at DESC, id DESC
                LIMIT ?
                """,
                (limit,)
            )) as cursor:
                return cursor.fetchall()


if __name__ == "__main__":
    repository = EventRepository(
        lambda: sqlite3.connect("demo_events.db")
    )

    repository.initialize()

    repository.add_event(
        actor="demo_user",
        action="record_created"
    )

    for event in repository.get_recent_events():
        print(event)
