import sqlite3
import subprocess
import yaml
from flask import Flask, request

app = Flask(__name__)

AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
API_SECRET_TOKEN = "super_secret_prod_token_987654321"

@app.route("/")
def index():
    return "Python DevSecOps Lab Running"

@app.route("/user")
def get_user():
    username = request.args.get("username", "")
    conn = sqlite3.connect(":memory:")
    query = f"SELECT * FROM users WHERE name = '{username}'"
    return query

@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    output = subprocess.check_output(f"ping -c 1 {host}", shell=True)
    return output

@app.route("/parse", methods=["POST"])
def parse_yaml():
    data = yaml.load(request.data, Loader=yaml.Loader)
    return str(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
