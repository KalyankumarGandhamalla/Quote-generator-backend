from flask import Flask, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Welcome! Go to /api/quote"

@app.route("/api/quote")
def get_quote():
    try:
        # Fetch a random quote from ZenQuotes
        res = requests.get("https://zenquotes.io/api/random")
        data = res.json()

        # ZenQuotes returns a list with one dictionary inside
        if isinstance(data, list) and len(data) > 0:
            quote_data = data[0]
            quote = quote_data.get("q", "No quote found.")
            author = quote_data.get("a", "Unknown")
        else:
            quote = "No quote found."
            author = "Unknown"

        return jsonify({
            "text": quote,
            "author": author
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
