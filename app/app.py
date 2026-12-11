from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/user")
def get_user():
    username = request.args.get("username", "")
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("SELECT 1 WHERE ? != ''", (username,))
    return jsonify({"user": username}), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)