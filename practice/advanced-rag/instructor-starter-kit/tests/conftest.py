"""Shared test safety: no test may reach the real personal PostgreSQL database.

api/index.py loads .env at import time, and psycopg connects through libpq (C), so the socket-level network
blocks in the test helpers do not stop it. Every test therefore starts with the DB_* settings removed and
psycopg.connect refusing. Tests that exercise the PostgreSQL path install their own fake connection.
"""
import psycopg
import pytest

DB_ENV = ("DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD", "DB_SCHEMA", "DB_SSLMODE")


@pytest.fixture(autouse=True)
def no_real_postgres(monkeypatch):
    for key in DB_ENV:
        monkeypatch.delenv(key, raising=False)

    def refuse(*args, **kwargs):
        raise AssertionError("real PostgreSQL connection attempted in tests")

    monkeypatch.setattr(psycopg, "connect", refuse)


class FakeCursor:
    def __init__(self, conn):
        self.conn = conn
        self.description = None

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def execute(self, query, params=None):
        self.conn.executed.append((query, params))
        if self.conn.fail is not None:
            raise self.conn.fail
        rows = self.conn.rows
        names = list(rows[0]) if rows else ["id", "source", "page", "content", "similarity"]
        self.description = [type("Col", (), {"name": n})() for n in names]
        self._rows = [tuple(r[n] for n in names) for r in rows]

    def fetchall(self):
        return self._rows

    def executemany(self, query, values):
        values = list(values)
        self.conn.writes.append(values)
        if self.conn.fail is not None:
            raise self.conn.fail


class FakePgConnection:
    """Records what would be sent to PostgreSQL. `fail` makes execute/executemany raise once called."""

    def __init__(self, rows=None, fail=None):
        self.rows, self.fail = rows or [], fail
        self.executed, self.writes = [], []
        self.commits = self.rollbacks = 0
        self.closed = False
        self.connect_kwargs = None

    def cursor(self):
        return FakeCursor(self)

    def commit(self):
        self.commits += 1

    def rollback(self):
        self.rollbacks += 1

    def close(self):
        self.closed = True


@pytest.fixture
def fake_pg(monkeypatch):
    """Fake personal PostgreSQL behind scripts.ingest.default_db (no network, no real database)."""
    import pgvector.psycopg

    conn = FakePgConnection()
    for key, value in zip(DB_ENV, ("db.invalid", "5432", "postgres", "test_user.project", "unused", "test_schema", "require")):
        monkeypatch.setenv(key, value)

    def connect(**kwargs):
        conn.connect_kwargs = kwargs
        return conn

    monkeypatch.setattr(psycopg, "connect", connect)
    monkeypatch.setattr(pgvector.psycopg, "register_vector", lambda c: None)
    return conn
