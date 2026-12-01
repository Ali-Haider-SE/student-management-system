"""Flask routes: thin handlers that delegate to the service layer."""
from flask import Flask, jsonify, render_template, request

from constants import (ERR_MODE, ERR_NOT_FOUND, HTTP_BAD_REQUEST, HTTP_CREATED,
                       HTTP_NOT_FOUND, HTTP_OK, VALID_MODES)
from processing import process
from services import StudentService, ValidationError

app = Flask(__name__)
service = StudentService()


@app.route("/")
def index():
    """Serve the browser page."""
    return render_template("index.html")


@app.route("/students", methods=["GET"])
def list_students():
    return jsonify(service.list_students()), HTTP_OK


@app.route("/students", methods=["POST"])
def create_student():
    try:
        record = service.create(request.get_json(silent=True))
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), HTTP_BAD_REQUEST
    return jsonify(record), HTTP_CREATED


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id: int):
    try:
        record = service.update(student_id, request.get_json(silent=True))
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), HTTP_BAD_REQUEST
    if record is None:
        return jsonify({"error": ERR_NOT_FOUND}), HTTP_NOT_FOUND
    return jsonify(record), HTTP_OK


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id: int):
    if not service.delete(student_id):
        return jsonify({"error": ERR_NOT_FOUND}), HTTP_NOT_FOUND
    return jsonify({"message": "student deleted"}), HTTP_OK


@app.route("/process", methods=["GET"])
def process_jobs():
    """Run four simulated jobs using ?mode=sequential|threaded|async."""
    mode = request.args.get("mode", "")
    if mode not in VALID_MODES:
        return jsonify({"error": ERR_MODE}), HTTP_BAD_REQUEST
    return jsonify(process(mode)), HTTP_OK


if __name__ == "__main__":
    app.run(debug=True)
