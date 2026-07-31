# """
# app.py
# -------
# Web backend — Flask server. Frontend browser ka apna
# speech recognition use karega, sirf text yahan aayega.
# Run: python app.py
# Phir browser mein: http://127.0.0.1:5000
# """

from flask import Flask, request, jsonify, render_template
from brain import process_query

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/ask", methods=["POST"])
def ask():
    data = request.get_json(force=True)
    query = data.get("query", "")
    response = process_query(query)
    return jsonify({"response": response})


if __name__ == "__main__":
    app.run(debug=True)