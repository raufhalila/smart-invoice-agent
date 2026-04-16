from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import webbrowser

from database import get_receipts, init_db


COLUMNS = [
    "id",
    "file_name",
    "store",
    "date",
    "total",
    "receipt_number",
    "payment_method",
    "currency",
]
HEADERS = [
    "ID",
    "File",
    "Store",
    "Date",
    "Total",
    "Receipt #",
    "Payment",
    "Currency",
]


def build_cells(receipt):
    cells = []

    for column in COLUMNS:
        value = receipt.get(column) or ""
        cells.append(f"<td>{escape(str(value))}</td>")

    return "".join(cells)


def build_table_rows():
    rows = []

    for receipt in get_receipts():
        rows.append(f"<tr>{build_cells(receipt)}</tr>")

    if rows:
        return "".join(rows)

    return """
    <tr>
        <td colspan="8">No receipts saved yet.</td>
    </tr>
    """


def build_page():
    rows = build_table_rows()
    headers = "".join(f"<th>{title}</th>" for title in HEADERS)

    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Receipts</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f4f4f4;
                margin: 0;
                padding: 24px;
            }}

            .box {{
                max-width: 1100px;
                margin: 0 auto;
                background: white;
                padding: 24px;
                border-radius: 12px;
                box-shadow: 0 8px 20px rgba(0, 0, 0, 0.08);
            }}

            .top {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                gap: 12px;
                margin-bottom: 20px;
                flex-wrap: wrap;
            }}

            h1 {{
                margin: 0;
                font-size: 28px;
            }}

            a {{
                text-decoration: none;
                color: white;
                background: #1f6feb;
                padding: 10px 14px;
                border-radius: 8px;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                font-size: 14px;
            }}

            th, td {{
                border-bottom: 1px solid #ddd;
                text-align: left;
                padding: 12px 10px;
            }}

            th {{
                background: #f0f3f8;
            }}

            tr:hover {{
                background: #fafafa;
            }}

            .table-wrap {{
                overflow-x: auto;
            }}
        </style>
    </head>
    <body>
        <div class="box">
            <div class="top">
                <h1>Saved Receipts</h1>
                <a href="/">Refresh</a>
            </div>
            <div class="table-wrap">
                <table>
                    <thead>
                        <tr>{headers}</tr>
                    </thead>
                    <tbody>
                        {rows}
                    </tbody>
                </table>
            </div>
        </div>
    </body>
    </html>
    """


class ReceiptHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return

        page = build_page().encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)

    def log_message(self, format, *args):
        return


def start_ui(host="127.0.0.1", port=8000):
    init_db()
    server = ThreadingHTTPServer((host, port), ReceiptHandler)
    url = f"http://{host}:{port}"

    print(f"Web UI running at {url}")
    webbrowser.open(url)
    server.serve_forever()


if __name__ == "__main__":
    start_ui()
