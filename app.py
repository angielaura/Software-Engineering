from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Fungsi koneksi db
def get_connection() :
    conn = sqlite3.connect('inventory.db')
    conn.row_factory = sqlite3.Row
    return conn

# Halaman Utama
@app.route('/')
def index():
    return render_template('index.html')

# Tambah Barang
@app.route('/add_item', methods=['GET', 'POST'])
def add_items() :
    if request.method == 'POST' :
        name = request.form['name']
        quantity = int(request.form['quantity'])
        price = int(request.form['price'])
        total_price = quantity * price
        category = request.form['category']
        
        conn = get_connection()
        conn.execute(
            'INSERT INTO items (name, quantity, price, total_price, category) VALUES (?, ?, ?, ?, ?)', (name, quantity, price, total_price, category)
        )

        conn.commit()
        conn.close()

        return redirect('/view_items')
    return render_template('add_item.html')

# Daftar Barang
@app.route('/view_items')
def view_items() :
    search = request.args.get("search", "").strip()
    category = request.args.get("category", "")
    sort = request.args.get("sort", "")

    query = "SELECT * FROM items WHERE 1=1"
    params = []

    if search:
        query += " AND name LIKE ?"
        params.append(f"%{search}%")

    if category:
        query += " AND category = ?"
        params.append(category)

    if sort == "asc":
        query += " ORDER BY quantity ASC"
    elif sort == "desc":
        query += " ORDER BY quantity DESC"

    conn = get_connection()
    items = conn.execute(query, params).fetchall()
    categories = [row['category'] for row in conn.execute("SELECT DISTINCT category FROM items").fetchall()]
    conn.close()

    return render_template(
        "view_items.html",
        items=items,
        categories=categories,
        search=search,
        selected_category=category,
        sort=sort
    )

# Hapus Barang
@app.route('/delete/<int:item_id>')
def delete_items(item_id) :
    conn = get_connection()
    conn.execute('DELETE FROM items WHERE id = ?', (item_id,))
    conn.commit()
    conn.close()
    return redirect('/view_items')

# Update Barang
@app.route('/update/<int:item_id>', methods=['GET', 'POST'])
def update_item(item_id) :
    conn = get_connection()

    if request.method == 'POST' :
        name = request.form['name']
        quantity = int(request.form['quantity'])
        price = int(request.form['price'])
        category = request.form['category']

        total_price = quantity * price

        conn.execute(
            'UPDATE items SET name = ?, quantity = ?, price = ?, total_price = ?, category = ? WHERE id = ?',
            (name, quantity, price, total_price, category, item_id)
        )

        conn.commit()
        conn.close()
        return redirect('/view_items')
    
    item = conn.execute('SELECT * FROM items WHERE id = ?', (item_id,)).fetchone()
    conn.close()
    return render_template('update_items.html', item=item)

if __name__ == '__main__' :
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
