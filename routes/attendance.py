from flask import Blueprint, jsonify
from models.db import get_conn

attendance_bp = Blueprint("attendance", __name__)

@attendance_bp.route("/attendance/<int:user_id>")
def attendance(user_id):
    conn, cur = get_conn()
    cur.execute("""
        SELECT date, status
        FROM attendance
        WHERE user_id=%s
    """, (user_id,))
    data = cur.fetchall()
    conn.close()
    return jsonify(data)
