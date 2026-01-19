from flask import Flask, jsonify, request
import mysql.connector
import os

api = Flask(__name__)

# Database config
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "db"),
    "user": os.getenv("DB_USER", "user"),
    "password": os.getenv("DB_PASSWORD", "password"),
    "database": os.getenv("DB_NAME", "feedbackdb"),
}

def get_connection():
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except mysql.connector.Error as err:
        print("Database connection failed:", err)
        raise


@api.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "OK"}), 200

@api.route("/data", methods=["GET"])
def get_data():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT id, author, feedback, created_at FROM feedback")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()
    return jsonify(rows), 200

@api.route("/feedback", methods=["POST"])
def add_data():
    data = request.form or request.json

    feedback = data.get("feedback")
    author = data.get("author")

    if not feedback:
        return jsonify({"error": "feedback is required"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO feedback (author, feedback) VALUES (%s, %s)",
        (author, feedback),
    )

    conn.commit()
    new_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return jsonify({
        "id": new_id,
        "author": author,
        "feedback": feedback
    }), 201

if __name__ == "__main__":
    api.run(host="0.0.0.0", port=int(os.getenv("PORT", 5001)))
