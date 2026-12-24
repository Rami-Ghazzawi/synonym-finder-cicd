from flask import Flask, request, jsonify
from flask_cors import CORS

from init_db import initialize_database
from db import get_synonyms

app = Flask(__name__)
CORS(app)

initialize_database()


@app.route("/synonym", methods=["GET"])
def synonym():

    word = request.args.get("word", "").strip()

    if not word:
        return jsonify({
            "error": "Please enter a word"
        }), 400

    synonyms = get_synonyms(word)

    if not synonyms:
        return jsonify({
            "word": word,
            "synonyms": [],
            "message": "Word not found"
        }), 404

    return jsonify({
        "word": word,
        "synonyms": synonyms
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
