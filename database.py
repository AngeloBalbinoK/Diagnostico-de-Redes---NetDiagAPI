import os
import sqlite3

DB_PATH = os.getenv("DB_PATH", "netdiag.db")


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            host TEXT NOT NULL,
            port INTEGER NOT NULL,
            ip TEXT,
            dns_ms REAL,
            tcp_open INTEGER NOT NULL,
            http_status INTEGER,
            http_latency_ms REAL,
            status TEXT NOT NULL,
            error TEXT,
            checked_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.commit()
    conn.close()


def save_check(data: dict) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO checks (
            host, port, ip, dns_ms, tcp_open,
            http_status, http_latency_ms, status, error
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            data["host"],
            data["port"],
            data["ip"],
            data["dns_ms"],
            1 if data["tcp_open"] else 0,
            data["http_status"],
            data["http_latency_ms"],
            data["status"],
            data["error"],
        ),
    )
    conn.commit()
    conn.close()


def get_history(limit: int = 20) -> list[dict]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT
            id, host, port, ip, dns_ms, tcp_open,
            http_status, http_latency_ms, status, error, checked_at
        FROM checks
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,),
    )
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows
