from flask import Blueprint, jsonify
from models.db import get_conn

faculty_bp = Blueprint("faculty", __name__)

@faculty_bp.route("/assignments")
def assignments():
    conn, cur = get_conn()
    cur.execute("SELECT * FROM assignments")
    data = cur.fetchall()
    conn.close()
    return jsonify(data)
