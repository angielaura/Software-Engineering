import sqlite3

conn = sqlite3.connect('inventory.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS items (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               quantity INTEGER NOT NULL,
               category TEXT NOT NULL
               )
''')

conn.commit()
conn.close()

print("Database berhasil dibuat!")