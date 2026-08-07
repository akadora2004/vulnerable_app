# Vulnerable App

FlaskとSQLiteで作成した、SQLインジェクション学習用の簡易Webアプリです。

同じ顧客名検索を「プレースホルダーを使用した安全な方法」と「入力値をSQL文へ直接埋め込む危険な方法」で実装し、検索結果の違いを比較できます。

> [!WARNING]
> このアプリには、学習のため意図的にSQLインジェクションの脆弱性を含めています。インターネットへ公開したり、実際の個人情報や認証情報を保存したりしないでください。

## 主な機能

- SQLiteデータベースと`purchases`テーブルの自動作成
- 10人分のサンプル購入データの登録
- 購入履歴の一覧表示
- プレースホルダーを使用した安全な顧客名検索
- f文字列で入力値を埋め込む危険な顧客名検索
- SQLインジェクションによる検索結果の違いの確認

## 使用技術

- Python
- Flask
- SQLite
- HTML（Jinjaテンプレート）

## ディレクトリ構成

```text
vulnerable_app/
├── README.md
└── ecsite/
    ├── app.py
    ├── shop.db                 # 初回起動時に作成
    └── templates/
        └── index.html
```

## データベース

`purchases`テーブルに購入履歴を保存します。

| カラム | 型 | 内容 |
|---|---|---|
| `id` | INTEGER | 購入履歴ID（自動採番） |
| `customer_id` | INTEGER | 顧客ID |
| `customer_name` | TEXT | 顧客名 |
| `product_id` | INTEGER | 商品ID |
| `product_name` | TEXT | 商品名 |
| `quantity` | INTEGER | 購入個数 |

## 起動方法

### 1. 仮想環境を作成

プロジェクトのルートディレクトリ（`README.md`がある場所）で実行します。

```bash
python3 -m venv .venv
```

仮想環境を使うと、このアプリで使用するPythonパッケージをほかのプロジェクトから分離できます。仮想環境の作成は最初の1回だけで構いません。

### 2. 仮想環境を有効化

macOSまたはLinuxの場合：

```bash
source .venv/bin/activate
```

Windowsのコマンドプロンプトの場合：

```bat
.venv\Scripts\activate.bat
```

Windows PowerShellの場合：

```powershell
.venv\Scripts\Activate.ps1
```

有効化されると、ターミナルの行頭に通常は`(.venv)`と表示されます。

### 3. Flaskをインストール

```bash
python -m pip install Flask
```

仮想環境を使わない場合もFlaskのインストールは必要です。ただし、プロジェクトごとに依存パッケージを管理できるため、仮想環境の利用を推奨します。

### 4. `ecsite`ディレクトリへ移動

```bash
cd ecsite
```

`shop.db`は相対パスで作成されるため、`ecsite`ディレクトリから起動してください。

### 5. アプリを起動

```bash
python app.py
```

起動後、ブラウザで次のURLを開きます。

```text
http://127.0.0.1:5000
```

初回起動時に`shop.db`と`purchases`テーブルが作成され、テーブルが空の場合だけ10件のサンプルデータが登録されます。

アプリを終了するには、起動したターミナルで`Ctrl+C`を押します。仮想環境を終了するときは、`ecsite`ディレクトリから戻った後でもそのまま次を実行できます。

```bash
deactivate
```

## 安全な検索と危険な検索

### 安全な検索

安全な検索では、SQL文の値を`?`に置き換え、入力値を第2引数として渡しています。

```python
cursor.execute("""
    SELECT * FROM purchases
    WHERE customer_name = ?
""", (customer_name,))
```

SQL文と入力値が分離されるため、入力内容はSQLではなく検索する文字列として扱われます。

### 危険な検索

危険な検索では、f文字列を使って入力値をSQL文へ直接埋め込んでいます。

```python
sql = f"""
    SELECT * FROM purchases
    WHERE customer_name = '{customer_name}'
"""
cursor.execute(sql)
```

入力内容がSQL文の一部として解釈されるため、SQLインジェクションが発生します。この書き方は実際のアプリでは使用してはいけません。

## 比較手順

1. 「安全に検索」と「危険な方法で検索」の両方で`田中太郎`を検索します。
2. どちらも田中太郎の購入履歴だけが表示されることを確認します。
3. 次の文字列を両方の検索欄へ入力します。

```sql
' OR '1'='1
```

安全な検索では、入力全体を顧客名として扱うため該当データは表示されません。

危険な検索では、最終的な条件が次のようになり、すべての購入履歴が表示されます。

```sql
WHERE customer_name = '' OR '1'='1'
```

`'1'='1'`は常に成立するため、`WHERE`の条件が全データに対して真になるからです。

## 学習ポイント

- SQLiteへの接続とテーブル作成
- `INSERT`、`SELECT`、`WHERE`の基本
- Flaskでのクエリパラメータの受け取り
- Jinjaを使った検索結果の表示
- SQLインジェクションが起きる理由
- プレースホルダーによるSQLインジェクション対策
