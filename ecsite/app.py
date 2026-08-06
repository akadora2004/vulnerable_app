from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("shop.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS purchases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            product_name TEXT,
            quantity INTEGER,
            customer_id INTEGER,
            product_id INTEGER
            )
    """)

    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

# このファイルが直接実行された場合だけ、中の処理を実行するという意味
# python app.py この実行方法なら条件が成立する
if __name__ == "__main__":
    init_db()
    app.run(debug=True)