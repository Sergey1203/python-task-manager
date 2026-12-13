import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, role TEXT)")
cur.executemany("INSERT INTO users (name, role) VALUES (?, ?)", [("ivan_dev", "student"), ("anna_qa", "tester")])
conn.commit()

def find_user_safe(username: str):
    cur.execute("SELECT id, name, role FROM users WHERE name = ?", (username,))
    return cur.fetchall()

print("1. оиск существующего (ivan_dev):", find_user_safe("ivan_dev"))
print("2. оиск несуществующего (petr):", find_user_safe("petr"))
print("3. опытка SQL-инъекции (' OR '1'='1):", find_user_safe("' OR '1'='1"))
conn.close()
