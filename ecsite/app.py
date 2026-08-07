from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("shop.db")
    cursor = conn.cursor()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS purchases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            customer_name TEXT,
            product_id INTEGER,
            product_name TEXT,
            quantity INTEGER
            )
    """)

    sample_data = [
        (1, '田中太郎', 101, 'ノート', 3),
        (2, '佐藤花子', 102, 'ボールペン', 2),
        (3, '鈴木一郎', 103, '消しゴム', 1),
        (4, '高橋美咲', 104, '定規', 5),
        (5, '伊藤健太', 101, 'ノート', 1),
        (6, '渡辺さくら', 105, '蛍光ペン', 4),
        (7, '山本大輔', 106, 'クリアファイル', 3),
        (8, '中村陽子', 107, 'はさみ', 1),
        (9, '小林直樹', 108, 'のり', 2),
        (10, '加藤愛', 102, 'ボールペン', 6)
    ]

    cursor.execute('SELECT COUNT(*) FROM purchases')
    # もしデータがまだ存在しない場合のみ、サンプルデータを挿入する
    # fetchone() は、クエリの結果から最初の行を取得するメソッド
    if cursor.fetchone()[0] == 0:
        cursor.executemany('''
            INSERT INTO purchases
            (customer_id, customer_name, product_id, product_name, quantity)
            VALUES (?, ?, ?, ?, ?)
        ''', sample_data)

    conn.commit()
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def index():
    customer_name = request.args.get('customer_name', '')

    conn = sqlite3.connect("shop.db")
    cursor = conn.cursor()

    # もし顧客名が入力されている場合は、その顧客名でフィルタリングする
    if customer_name:
        cursor.execute("""
            SELECT id, customer_id, customer_name,
                   product_id, product_name, quantity
            FROM purchases
            WHERE customer_name = ?
        """, (customer_name,))
    # もし顧客名が入力されていない場合は、全ての購入履歴を取得する
    else:
        cursor.execute("""
            SELECT id, customer_id, customer_name,
                   product_id, product_name, quantity
            FROM purchases
        """)

    purchases = cursor.fetchall()
    conn.close()

    return render_template(
        'index.html',
        purchases=purchases
    )

@app.route('/unsafe')
def unsafe_search():
    customer_name = request.args.get('customer_name', '')

    conn = sqlite3.connect("shop.db")
    cursor = conn.cursor()

    if customer_name:
        sql = f"""
            SELECT id, customer_id, customer_name,
                   product_id, product_name, quantity
            FROM purchases
            WHERE customer_name = '{customer_name}'
        """

        cursor.execute(sql)
    else:
        cursor.execute("""
            SELECT id, customer_id, customer_name,
                   product_id, product_name, quantity
            FROM purchases
        """)

    purchases = cursor.fetchall()
    conn.close()

    return render_template(
        'index.html',
        purchases=purchases
    )

# このファイルが直接実行された場合だけ、中の処理を実行するという意味
# python app.py この実行方法なら条件が成立する
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
