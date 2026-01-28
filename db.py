import sqlite3

connection = sqlite3.connect("itstep_DB.sl3", timeout=5)
cur = connection.cursor()

try:
    cur.execute("CREATE TABLE first_table (name TEXT);")
    connection.commit()
except sqlite3.OperationalError:
    pass

cur.execute("INSERT INTO first_table (name) VALUES ('Nick');")
cur.execute("INSERT INTO first_table (name) VALUES ('Ann');")
cur.execute("INSERT INTO first_table (name) VALUES ('Kats');")
cur.execute("INSERT INTO first_table (name) VALUES ('John');")
connection.commit()

cur.execute("SELECT rowid, name FROM first_table;")
print(cur.fetchall())

cur.execute("UPDATE first_table SET name='Kate' WHERE rowid=3;")
connection.commit()

cur.execute("DELETE FROM first_table WHERE rowid=4;")
connection.commit()

cur.execute("SELECT rowid, name FROM first_table;")
print(cur.fetchall())

cur.execute("DROP TABLE first_table;")
connection.commit()

connection.close()