import os
import sqlite3
from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)

# Có DB_HOST (docker-compose) -> dùng MySQL; không có -> dùng SQLite (chạy local / Render)
USE_MYSQL = bool(os.environ.get("DB_HOST"))
PH = "%s" if USE_MYSQL else "?"

PAGE = """<!doctype html><meta charset="utf-8">
<title>de03 - Users</title>
<h1>Danh sách users - de03 ca2 </h1>
<form method="post" action="/add">
  <input name="name" placeholder="Tên user" required>
  <button>Thêm</button>
</form>
<table border="1" cellpadding="6" style="margin-top:12px">
<tr><th>ID</th><th>Name</th></tr>
{% for u in users %}<tr><td>{{ u[0] }}</td><td>{{ u[1] }}</td></tr>{% endfor %}
</table>"""
<p>ca2</p>

def get_db():
    if USE_MYSQL:
        import mysql.connector
        return mysql.connector.connect(
            host=os.environ["DB_HOST"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            database=os.environ["DB_NAME"],
            charset="utf8mb4",
        )
    conn = sqlite3.connect(os.environ.get("SQLITE_PATH", "users.db"))
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL)"
    )
    return conn


@app.route("/")
def home():
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT id, name FROM users ORDER BY id")
    users = cur.fetchall()
    db.close()
    return render_template_string(PAGE, users=users)


@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("name", "").strip()
    if name:
        db = get_db()
        cur = db.cursor()
        cur.execute(f"INSERT INTO users (name) VALUES ({PH})", (name,))
        db.commit()
        db.close()
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
