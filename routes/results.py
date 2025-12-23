from flask import Blueprint, jsonify
from models.db import get_conn

results_bp = Blueprint("results", __name__)

@results_bp.route("/results/<int:user_id>", methods=["GET"])
def get_results(user_id):
    conn, cur = get_conn()
    cur.execute("""
        SELECT c.title, r.score
        FROM results r
        JOIN courses c ON r.course_id = c.id
        WHERE r.user_id = %s
    """, (user_id,))
    data = cur.fetchall()
    conn.close()
    return jsonify(data)
