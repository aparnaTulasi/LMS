from flask import Blueprint, jsonify
from models.db import get_db

courses_bp = Blueprint("courses", __name__)

@courses_bp.route("/courses")
def get_courses():
    conn, cur = get_db()
    cur.execute("SELECT * FROM courses")
    data = cur.fetchall()
    conn.close()
    return jsonify(data)
