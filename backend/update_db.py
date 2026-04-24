import sqlite3

conn = sqlite3.connect('sql_app.db')
c = conn.cursor()

images = {
    1: "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?q=80&w=800&auto=format&fit=crop",
    2: "https://images.unsplash.com/photo-1595225476474-87563907a212?q=80&w=800&auto=format&fit=crop",
    3: "https://images.unsplash.com/photo-1523275335684-37898b6baf30?q=80&w=800&auto=format&fit=crop",
    4: "https://images.unsplash.com/photo-1505843490538-5133c6c7d0e1?q=80&w=800&auto=format&fit=crop"
}

for i, url in images.items():
    c.execute('UPDATE products SET image_url=? WHERE id=?', (url, i))

conn.commit()
conn.close()
print("DB images updated!")
