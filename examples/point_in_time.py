"""Illustration with synthetic data (not the production code): return only what was known at the asked moment."""
import sqlite3


def build() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute("create table revenue(company text, period text, value real, usable_from text)")
    connection.executemany("insert into revenue values(?,?,?,?)", [
        ("SYN", "2025Q4", 100.0, "2026-02-10"), ("SYN", "2025Q4", 92.0, "2026-05-01")])  # original, then restated
    return connection


def as_of(connection: sqlite3.Connection, company: str, period: str, when: str):
    row = connection.execute("select value from revenue where company=? and period=? and usable_from<=? order by usable_from desc limit 1",
                             (company, period, when)).fetchone()
    return row[0] if row else None
