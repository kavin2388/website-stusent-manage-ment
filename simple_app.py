from flask import Flask, request, jsonify

app = Flask(__name__)

students = []

@app.route("/add", methods=["POST"])
def add_student():
    # Check if request contains JSON
    if not request.is_json:
        return jsonify({"error": "Request must be JSON"}), 400

    data = request.get_json()

    # Optional: basic validation
    required_fields = ["id", "name", "department", "marks"]
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing field: {field}"}), 400

    students.append(data)
    return jsonify({"message": "Student added successfully"}), 201


@app.route("/students", methods=["GET"])
def view_students():
    return jsonify(students), 200


if __name__ == "__main__":
    app.run(debug=True)
