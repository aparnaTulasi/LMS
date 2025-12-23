from flask import Blueprint, jsonify
from models.db import get_conn

student_bp = Blueprint("student", __name__)

@student_bp.route("/profile/<int:user_id>")
def profile(user_id):
    conn, cur = get_conn()
    cur.execute("SELECT * FROM students WHERE user_id=%s", (user_id,))
    data = cur.fetchone()
    conn.close()
    return jsonify(data)

@student_bp.route("/results/<int:user_id>")
def results(user_id):
    conn, cur = get_conn()
    cur.execute("SELECT * FROM results WHERE user_id=%s", (user_id,))
    data = cur.fetchall()
    conn.close()
    return jsonify(data)

@student_bp.route("/payments/<int:user_id>")
def payments(user_id):
    conn, cur = get_conn()
    cur.execute("SELECT * FROM payments WHERE user_id=%s", (user_id,))
    data = cur.fetchall()
    conn.close()
    return jsonify(data)

@student_bp.route("/attendance/<int:user_id>")
def attendance(user_id):
    conn, cur = get_conn()
    cur.execute("SELECT * FROM attendance WHERE user_id=%s", (user_id,))
    data = cur.fetchall()
    conn.close()
    return jsonify(data)
