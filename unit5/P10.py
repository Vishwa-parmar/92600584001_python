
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

data = [
    (1, 'Rahul', 'MCA', 85),
    (2, 'Priya', 'BCA', 90),
    (3, 'Aarav', 'MCA', 75),
    (4, 'Sneha', 'BCA', 95),
    (5, 'Rohan', 'MCA', 80)
]

cur.executemany("INSERT INTO Students VALUES (?, ?, ?, ?)", data)
conn.commit()

print("Using fetchone():")
cur.execute("SELECT * FROM Students")
print(cur.fetchone())

print("\nUsing fetchmany():")
cur.execute("SELECT * FROM Students")
print(cur.fetchmany(3))

print("\nUsing fetchall():")
cur.execute("SELECT * FROM Students")
print(cur.fetchall())

conn.close()
