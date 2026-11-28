# app.py
from flask import Flask, jsonify

app = Flask(__name__)

def greet(name: str = "Jenkins") -> str:
    name = (name or "").strip() or "Jenkins"
    return f"Hello, {name}!"

def add(a: int, b: int) -> int:
    return a + b

@app.route("/")
def index():
    return jsonify(message=greet())

@app.route("/health")
def health():
    return jsonify(status="ok")

def main():
    print(greet())

if __name__ == "__main__":
    main()
