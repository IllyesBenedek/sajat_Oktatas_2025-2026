import sqlite3

adatbazis = sqlite3.connect("school.db")
conn = adatbazis.cursor()

# 1. feladat
conn.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    class TEXT NOT NULL,
    email TEXT NOT NULL,
    grade INTEGER NOT NULL
)
""")

# 2. feladat
conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?, ?, ?, ?)
""", ("Zokni Zoltán", "11.A", "zokni.zoltan@than.hu", 5))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?, ?, ?, ?)
""", ("Krumpli Kázmér", "11.B", "krumpli.kazmer@than.hu", 4))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?, ?, ?, ?)
""", ("Pacal Pál", "12.A", "pacal.pal@than.hu", 3))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?, ?, ?, ?)
""", ("Virsli Vilmos", "11.C", "virsli.vilmos@than.hu", 2))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?, ?, ?, ?)
""", ("Büdös Bence", "11.A", "budos.bence@than.hu", 5))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?, ?, ?, ?)
""", ("Puding Piroska", "11.C", "puding.piroska@than.hu", 3))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?, ?, ?, ?)
""", ("Kolbász Károly", "12.A", "kolbasz.karoly@than.hu", 1))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?, ?, ?, ?)
""", ("Répa Rezső", "11.B", "repa.rezso@than.hu", 4))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?, ?, ?, ?)
""", ("Uborka Ubul", "11.C", "uborka.ubu@than.hu", 2))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?, ?, ?, ?)
""", ("Palacsinta Panka", "12.B", "palacsinta.panka@than.hu", 5))

# 3. feladat
conn.execute("""
UPDATE students
SET class = ?
WHERE name = ?
""", ("12.B", "Krumpli Kázmér"))

# 4. feladat
conn.execute("""
UPDATE students
SET grade = ?
WHERE name = ?
""", (5, "Krumpli Kázmér"))

# 4.2. feladat
conn.execute("""
UPDATE students
SET grade = ?
WHERE name = ?
""", (1, "Kolbász Károly"))

# 5. feladat
conn.execute("""
UPDATE students
SET email = ?
WHERE class = ?
""", ("Ibisz.tanulo@wesko.hu", "11.C"))

# 6. feladat
conn.execute("""
UPDATE students
SET grade = ?
WHERE grade = ?
""", (5, 3))

# 7. feladat
conn.execute("""
SELECT name, class, grade
FROM students
WHERE grade >= ?
""", (4,))
print("\n--- 7. feladat (jegy >= 4) ---")
for sor in conn.fetchall():
    print(sor)

# 8. feladat
conn.execute("""
SELECT *
FROM students
WHERE class = ? OR class = ?
""", ("11.A", "11.B"))
print("\n--- 8. feladat (11.A vagy 11.B) ---")
for sor in conn.fetchall():
    print(sor)

# 9. feladat
conn.execute("""
SELECT *
FROM students
WHERE grade BETWEEN ? AND ?
""", (3, 5))
print("\n--- 9. feladat (jegy 3–5) ---")
for sor in conn.fetchall():
    print(sor)

# 10. feladat
conn.execute("""
SELECT *
FROM students
WHERE class = ? AND grade >= ?
""", ("11.C", 3))
print("\n--- 10. feladat (11.C és jegy >= 3) ---")
for sor in conn.fetchall():
    print(sor)

adatbazis.commit()
adatbazis.close()
