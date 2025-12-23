from flask import Blueprint, jsonify
from models.db import get_conn

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/courses")
def courses():
    conn, cur = get_conn()
    cur.execute("SELECT * FROM courses")
    data = cur.fetchall()
    conn.close()
    return jsonify(data)
