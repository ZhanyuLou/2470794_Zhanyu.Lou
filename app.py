
from flask import Flask, render_template, jsonify, request
import json
import os

app = Flask(__name__)

# Local database (JSON file)
DB_FILE = "books.json"

def load_books():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w") as f:
            json.dump([], f)
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_books(books):
    with open(DB_FILE, "w") as f:
        json.dump(books, f, indent=2)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/books", methods=["GET"])
def get_books():
    return jsonify(load_books())

@app.route("/api/books/add", methods=["POST"])
def add_book():
    data = request.json
    books = load_books()
    books.append(data)
    save_books(books)
    return jsonify({"status": "success", "message": "Book added"})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
