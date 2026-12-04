
import sqlite3

conn = sqlite3.connect("Student.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS Students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    course TEXT,
    marks INTEGER
)
""")

cur.execute("DELETE FROM Students")

cur.execute("INSERT INTO Students VALUES (1, 'Rahul', 'MCA', 85)")
cur.execute("INSERT INTO Students VALUES (2, 'Priya', 'BCA', 90)")
cur.execute("INSERT INTO Students VALUES (3, 'Aarav', 'MCA', 75)")
cur.execute("INSERT INTO Students VALUES (4, 'Sneha', 'BCA', 95)")

conn.commit()

cur.execute("SELECT * FROM Students")

for row in cur.fetchall():
    print(row)

conn.close()
