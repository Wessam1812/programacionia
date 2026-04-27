from flask import Flask, request, render_template
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# SIMULACIÓN de Amazon Rekognition
def fake_rekognition():
    return [
        {"name": "Clothing", "confidence": 95.2},
        {"name": "Shirt", "confidence": 89.7},
        {"name": "Fashion", "confidence": 88.1}
    ]


@app.route("/", methods=["GET", "POST"])
def index():
    results = []

    if request.method == "POST":
        file = request.files["image"]

        if file:
            path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(path)

            # aquí simulas el análisis de IA
            results = fake_rekognition()

    return render_template("index.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)