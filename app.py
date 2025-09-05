from flask import Flask, jsonify
import mysql.connector, os

app = Flask(__name__)

DB = {
    "host": os.getenv("DB_HOST", "db"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "root123"),
    "database": os.getenv("DB_NAME", "appdb"),
}

@app.get("/")
def home():
    return "Flask + MySQL + Docker works!"

@app.get("/users")
def users():
    try:
        conn = mysql.connector.connect(**DB)
        cur = conn.cursor()
        cur.execute("SELECT id, name FROM users")
        rows = [{"id": r[0], "name": r[1]} for r in cur.fetchall()]
        cur.close(); conn.close()
        return jsonify(rows)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
