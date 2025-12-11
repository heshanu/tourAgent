from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename
import os
from config import Config
from services.document_service import process_pdf
from services.chat_service import get_chat_response

app = Flask(__name__)
app.config.from_object(Config)
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload_pdf():
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400
    file = request.files["file"]
    if not file.filename.endswith(".pdf"):
        return jsonify({"error": "Only PDF files allowed"}), 400
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)
    process_pdf(filepath)
    return jsonify({"status": "PDF processed"})

@app.route("/chat", methods=["POST"])
def chat():
    query = request.json.get("query")
    if not query:
        return jsonify({"error": "No query provided"}), 400
    response = get_chat_response(query)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
