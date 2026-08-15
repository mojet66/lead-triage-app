from unittest import result

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
from pipeline import run_pipeline

app = Flask(__name__)
CORS(app)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
OUTPUT_FOLDER = "output"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return {
        "message": "Lead Triage API is running!"
    }

@app.route("/upload", methods=["POST"])
def upload_file():

    if "file" not in request.files:
        return jsonify({
            "error": "No file uploaded."
        }), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({
            "error": "No file selected."
        }), 400

    save_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    file.save(save_path)

    output_path = os.path.join(
    "output",
    "qualified_leads.csv")


    result = run_pipeline(
    save_path,
    output_path)

    
    return jsonify({
    "message": "Analysis complete.",
    "filename": file.filename,
    "summary": result["summary"],
    "top_leads": result["top_leads"]})

@app.route("/download", methods=["GET"])
def download_file():

    file_path = os.path.join(
        OUTPUT_FOLDER,
        "qualified_leads.csv"
    )

    if not os.path.exists(file_path):
        return jsonify({
            "error": "No analysed file found."
        }), 404

    return send_file(
        file_path,
        as_attachment=True,
        download_name="qualified_leads.csv"
    )

if __name__ == "__main__":
    app.run(debug=True)