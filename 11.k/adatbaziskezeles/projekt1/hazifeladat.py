

import sqlite3

adatbazis = sqlite3.connect("school.db")

conn = adatbazis.cursor()

conn.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    class TEXT NOT NULL,
    email TEXT NOT NULL,
    grade INTEGER NOT NULL
)
""")

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?,?,?,?)
""", ("Zokni Zoltán", "11.A", "zokni.zoltan@than.hu", 5))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?,?,?,?)
""", ("Krumpli Kázmér", "11.B", "krumpli.kazmer@than.hu", 4))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?,?,?,?)
""", ("Pacal Pál ", "12.A", "pacal.pal@than.hu", 3))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?,?,?,?)
""", ("Virsli Vilmos", "11.C", "virsli.vilmos@than.hu", 2))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?,?,?,?)
""", ("Büdös Bence", "11.A", "budos.bence@than.hu", 5))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?,?,?,?)
""", ("Puding Piroska", "11.C", "puding.piroska@than.hu", 3))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?,?,?,?)
""", ("Kolbász Károly", "12.A", "kolbasz.karoly@than.hu", 1))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?,?,?,?)
""", ("Répa Rezső", "11.B", "repa.rezso@than.hu", 4))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?,?,?,?)
""", ("Uborka Ubul", "11.C", "uborka.ubu@than.hu", 2))

conn.execute("""
INSERT INTO students(name, class, email, grade)
VALUES(?,?,?,?)
""", ("Palacsinta Panka", "12.B", "palacsinta.panka@than.hu", 5))

conn.execute("""UPDATE students
SET class = "12.B"
where name = "Krumpli Kázmér"
""")

conn.execute("""UPDATE students
SET GRADE = ?
WHERE name = ?
""", (5, "Krumpli Kázmér"))

conn.execute("""UPDATE students
SET GRADE = 1
WHERE name = "Kolbász Károly"
""", )

conn.execute(""" UPDATE students
SET email = "Ibisz.tanulo@wesko.hu"
WHERE class = "11.C"
""")

conn.execute(""" UPDATE students
SET grade = 5
WHERE grade = 3
""")

conn.execute(""" UPDATE students
SELECT name, class, grade FROM students
WHERE grade >= 4
""")

conn.execute("""
SELECT * FROM students
WHERE class = "11.A" OR class = "11.B"
""")

conn.execute("""
SELECT * FROM students
WHERE grade BETWEEN 3 AND 5
""")

conn.execute("""
SELECT *
FROM students
WHERE class = "11.C" AND grade >= 3
""")
