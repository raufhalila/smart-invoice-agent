import sqlite3


DB_NAME = "receipts.db"
RECEIPT_FIELDS = [
    "store",
    "date",
    "total",
    "receipt_number",
    "payment_method",
    "currency",
]


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS receipts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_name TEXT,
                store TEXT,
                date TEXT,
                total TEXT,
                receipt_number TEXT,
                payment_method TEXT,
                currency TEXT
            )
            """
        )


def save_receipt(file_name, data):
    values = [file_name]
    values.extend(data.get(field) for field in RECEIPT_FIELDS)

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO receipts (
                file_name,
                store,
                date,
                total,
                receipt_number,
                payment_method,
                currency
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            tuple(values),
        )


def get_receipts():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM receipts ORDER BY id DESC").fetchall()

    return [dict(row) for row in rows]
