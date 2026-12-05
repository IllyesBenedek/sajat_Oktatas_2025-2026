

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

conn.execute("""
INSERT INTO students(nev, osztaly, E-mail, jegy)
VALUES(?,?,?,?)
""", ("Zokni Zoltán", "11.A", "zokni.zoltan@than.hu", 5))

conn.execute("""
INSERT INTO students(nev, osztaly, E-mail, jegy)
VALUES(?,?,?,?)
""", ("Krumpli Kázmér", "11.B", "krumpli.kazmer@than.hu", 4))

conn.execute("""
INSER INTO students(nev, osztaly, E-mail, jegy)
VALUES(?,?,?,?)
""", ("Pacal Pál ", "12.A", "pacal.pal@than.hu", 4))

conn.execute("""
INSER INTO students(nev, osztaly, E-mail, jegy)
VALUES(?,?,?,?)
""", ("Virsli Vilmos", "11.C", "virsli.vilmos@than.hu", 2))
