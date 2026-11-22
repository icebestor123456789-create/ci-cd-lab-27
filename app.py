"""Простое REST API на Flask для лабораторной работы по CI/CD."""
from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/health")
def health():
    """Проверка работоспособности сервиса."""
    return jsonify(status="ok")


@app.route("/api/add")
def add():
    """Сложение двух чисел: /api/add?a=2&b=3."""
    try:
        a = float(request.args["a"])
        b = float(request.args["b"])
    except (KeyError, ValueError):
        return jsonify(error="parameters a and b must be numbers"), 400
    return jsonify(result=a + b)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
