from flask import Flask, render_template, request, jsonify
import random
import string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()

    length = int(data["length"])
    uppercase = data["uppercase"]
    lowercase = data["lowercase"]
    numbers = data["numbers"]
    symbols = data["symbols"]

    characters = ""

    if uppercase:
        characters += string.ascii_uppercase

    if lowercase:
        characters += string.ascii_lowercase

    if numbers:
        characters += string.digits

    if symbols:
        characters += string.punctuation

    if characters == "":
        return jsonify({"password": "Please select at least one option."})

    password = ''.join(random.choice(characters) for _ in range(length))

    return jsonify({"password": password})

if __name__ == "__main__":
    app.run(debug=True)