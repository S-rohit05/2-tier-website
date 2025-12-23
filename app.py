from flask import Flask, request, redirect, render_template_string
import mysql.connector
import os

app = Flask(__name__)

DB_CONFIG = {
    "host": os.environ.get("MYSQL_HOST", "mysql"),
    "user": os.environ.get("MYSQL_USER", "root"),
    "password": os.environ.get("MYSQL_PASSWORD", "root"),
    "database": os.environ.get("MYSQL_DB", "devops")
}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Flask + MySQL</title>
</head>
<body>
    <h1>Messages from MySQL</h1>

    <form method="POST">
        <input type="text" name="message" placeholder="Enter message" required>
        <button type="submit">Add</button>
    </form>

    <ul>
    {% for msg in messages %}
        <li>{{ msg }}</li>
    {% endfor %}
    </ul>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    if request.method == "POST":
        message = request.form["message"]
        cursor.execute(
            "INSERT INTO messages (message) VALUES (%s)",
            (message,)
        )
        conn.commit()
        return redirect("/")

    cursor.execute("SELECT message FROM messages ORDER BY created_at DESC;")
    messages = [row[0] for row in cursor.fetchall()]

    cursor.close()
    conn.close()

    return render_template_string(HTML_TEMPLATE, messages=messages)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
