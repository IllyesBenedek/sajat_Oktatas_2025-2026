

import sqlite3

adatbazis = sqlite3.connect("school.db")

conn = adatbazis.cursor()

conn.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    class TEXT NOT NULL,
    email TEXT NOTT NULL,
    grade INTEGER NOT NULL
)
""")
