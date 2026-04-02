import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "crm.db")

STATUS_LABELS = {
    "new": "🆕 Новая",
    "in_progress": "🔄 В работе",
    "done": "✅ Закрыта",
}


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    status_filter = request.args.get("status", "all")
    conn = get_db()
    if status_filter == "all":
        rows = conn.execute(
            "SELECT * FROM applications ORDER BY created_at DESC"
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM applications WHERE status = ? ORDER BY created_at DESC",
            (status_filter,)
        ).fetchall()
    conn.close()

    counts = {}
    conn2 = get_db()
    for s in ["new", "in_progress", "done"]:
        counts[s] = conn2.execute(
            "SELECT COUNT(*) FROM applications WHERE status = ?", (s,)
        ).fetchone()[0]
    counts["all"] = sum(counts.values())
    conn2.close()

    return render_template("index.html", rows=rows, status_filter=status_filter,
                           counts=counts, STATUS_LABELS=STATUS_LABELS)


@app.route("/update_status/<int:app_id>", methods=["POST"])
def update_status(app_id):
    new_status = request.form.get("status")
    conn = get_db()
    conn.execute("UPDATE applications SET status = ? WHERE id = ?", (new_status, app_id))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
