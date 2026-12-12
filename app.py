import ipaddress
import os
import sqlite3
import subprocess
import yaml
from flask import Flask, jsonify, request

app = Flask(__name__)


def is_valid_host(host: str) -> bool:
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return False


@app.route("/")
def index():
    return jsonify({"status": "ok"})


@app.route("/user")
def get_user():
    username = request.args.get("username", "")
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS users (name TEXT)")
    cur.execute("SELECT name FROM users WHERE name = ?", (username,))
    rows = [r[0] for r in cur.fetchall()]
    conn.close()
    return jsonify({"users": rows})


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    if not is_valid_host(host):
        return jsonify({"error": "invalid host"}), 400
    result = subprocess.run(
        ["ping", "-c", "1", host],
        capture_output=True,
        text=True,
        timeout=5,
        check=False,
    )
    return jsonify({"returncode": result.returncode, "output": result.stdout})


@app.route("/parse", methods=["POST"])
def parse_yaml():
    data = yaml.safe_load(request.data)
    return jsonify({"parsed": data})


if __name__ == "__main__":
    host = os.environ.get("APP_HOST", "127.0.0.1")
    port = int(os.environ.get("APP_PORT", "5000"))
    app.run(host=host, port=port, debug=False)
