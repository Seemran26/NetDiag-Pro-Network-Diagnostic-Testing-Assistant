
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DATABASE_PATH = (
    Path(__file__).resolve().parents[3] / "netdiag_history.db"
)


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS diagnostic_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                status TEXT NOT NULL,
                dns_status TEXT,
                tcp_status TEXT,
                http_status TEXT,
                response_time_ms REAL,
                created_at TEXT NOT NULL
            )
        """)


def save_diagnostic(result):
    diagnostics = result.get("diagnostics", {})

    dns = diagnostics.get("dns", {})
    tcp = diagnostics.get("tcp", {})
    http = diagnostics.get("http", {})

    response_time = sum(
        item.get("response_time_ms", 0)
        for item in (dns, tcp, http)
    )

    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO diagnostic_history (
                url, status, dns_status, tcp_status,
                http_status, response_time_ms, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            result.get("url", ""),
            result.get("status", "unknown"),
            dns.get("status"),
            tcp.get("status"),
            http.get("status"),
            response_time,
            datetime.now(timezone.utc).isoformat()
        ))

        return cursor.lastrowid


def get_history():
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT * FROM diagnostic_history
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]

