from flask import Flask, request
import sqlite3

app = Flask(__name__)
DB = "demo_users.db"

def init_db():
    con = sqlite3.connect(DB)
    con.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT
        )
    """)
    con.execute("DELETE FROM users")
    con.executemany(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        [
            ("alice", "alice123"),
            ("bob", "bobpass"),
            ("student", "labpass123")
        ]
    )
    con.commit()
    con.close()

PAGE = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Local SQL Injection Lab</title>
  <style>
    body { font-family: Arial, sans-serif; background:#eef2f6; margin:0; padding:40px; }
    .box { max-width:600px; margin:auto; background:white; padding:28px;
           border-radius:12px; box-shadow:0 4px 18px #0001; }
    h1 { color:#173b53; }
    input { display:block; width:100%; box-sizing:border-box; padding:11px;
            margin:10px 0; border:1px solid #ccd5dd; border-radius:6px; }
    button { padding:11px 18px; background:#173b53; color:white; border:0;
             border-radius:6px; cursor:pointer; }
    .note { color:#526575; font-size:14px; }
    .result { margin-top:18px; padding:12px; background:#f1f4f6; border-radius:7px; }
    table { width:100%; border-collapse:collapse; margin-top:10px; }
    th,td { text-align:left; border-bottom:1px solid #ccd5dd; padding:8px; }
    code { overflow-wrap:anywhere; }
  </style>
</head>
<body>
<div class="box">
  <h1>Student Login</h1>
  <p class="note">Local SQL injection practical. Demo accounts only.</p>
  <form method="POST">
    <label>Username</label>
    <input name="username" required>
    <label>Password</label>
    <input name="password" type="password" required>
    <button type="submit">Login</button>
  </form>
  __RESULT__
  <p class="note">This deliberately vulnerable page is for an isolated classroom demo only.</p>
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def login():
    result = ""
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        # INTENTIONALLY VULNERABLE: user input is concatenated into SQL.
        query = (
            "SELECT id, username, password FROM users "
            f"WHERE username='{username}' AND password='{password}'"
        )
        con = sqlite3.connect(DB)
        try:
            rows = con.execute(query).fetchall()
            if rows:
                result = "<div class='result'><b>Query returned rows:</b><table><tr><th>ID</th><th>Username</th><th>Password</th></tr>"
                for row in rows:
                    result += "<tr>" + "".join(f"<td>{value}</td>" for value in row) + "</tr>"
                result += "</table></div>"
            else:
                result = "<div class='result'>Login rejected.</div>"
        except sqlite3.Error as exc:
            result = "<div class='result'>SQL error: " + str(exc) + "</div>"
        finally:
            con.close()
    return PAGE.replace("__RESULT__", result)

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)
