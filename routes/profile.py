from flask import Blueprint, jsonify
from models.db import get_conn

profile_bp = Blueprint("profile", __name__)

@profile_bp.route("/profile/<int:user_id>")
def profile(user_id):
    conn, cur = get_conn()
    cur.execute("SELECT id, name, email, role FROM users WHERE id=%s", (user_id,))
    data = cur.fetchone()
    conn.close()
    return jsonify(data)
