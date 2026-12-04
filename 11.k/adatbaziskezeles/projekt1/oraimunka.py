

import sqlite3

adatbazis = sqlite3.connect("Wesko.db")

conn = adatbazis.cursor()

conn.execute("""
CREATE TABLE IF NOT EXISTS iskola(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nev TEXT,
    osztaly TEXT,
    anyja_neve TEXT,
    jegy INTEGER
    )
""")

conn.execute("""
INSERT INTO iskola( nev, osztaly, anyja_neve, jegy)
VALUES(?,?,?,?)
""", ("Vicc Elek", "11.I", "Basz Szonja", 5))


conn.execute("""
INSERT INTO iskola( nev, osztaly, anyja_neve, jegy)
VALUES(?,?,?,?)
""", ("Vicc Imre", "11.I", "Basz Szonja", 5))

conn.execute("""
INSERT INTO iskola( nev, osztaly, anyja_neve, jegy)
VALUES(?,?,?,?)
""", ("Luca Mária", "11.I", "Basz Szonja", 5))


conn.execute("SELECT * FROM iskola")

mentes = conn.fetchall()

conn.execute("SELECT nev FROM iskola where id = ?", (3,))

elso_lekerdezes = conn.fetchall()
print("\n____3. id-val rendelkező tanuló____")
for sor in elso_lekerdezes:
    print(sor)

for elem in mentes:
    print(elem)

conn.execute("""DELETE FROM iskola
where id = ?""", (11,))

conn.execute("""UPDATE iskola
SET nev = ? where id = ?""", ("Pacal Pál", 8))

adatbazis.commit()
adatbazis.close()
