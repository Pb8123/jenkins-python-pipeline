from flask import Flask, jsonify

app = Flask(__name__)


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


@app.route("/")
def home():
    return jsonify({
        "message": "Hello from Container World"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
