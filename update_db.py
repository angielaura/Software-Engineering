import sqlite3

conn = sqlite3.connect('inventory.db')
cursor = conn.cursor()

# Ambil semua kolom
cursor.execute("PRAGMA table_info(items)")
columns = [col[1] for col in cursor.fetchall()]

# Tambahkan kolom price
if "price" not in columns:
    cursor.execute("ALTER TABLE items ADD COLUMN price INTEGER DEFAULT 0")
    print("Kolom 'price' berhasil ditambahkan!")
else:
    print("Kolom 'price' sudah ada.")

# Tambahkan kolom total_price
if "total_price" not in columns:
    cursor.execute("ALTER TABLE items ADD COLUMN total_price INTEGER DEFAULT 0")
    print("Kolom 'total_price' berhasil ditambahkan!")
else:
    print("Kolom 'total_price' sudah ada.")

conn.commit()
conn.close()
