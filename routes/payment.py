from flask import Blueprint, jsonify
from models.db import get_conn

payments_bp = Blueprint("payments", __name__)

@payments_bp.route("/payments/<int:user_id>")
def payments(user_id):
    conn, cur = get_conn()
    cur.execute("""
        SELECT amount, paid_on
        FROM payments
        WHERE user_id=%s
    """, (user_id,))
    data = cur.fetchall()
    conn.close()
    return jsonify(data)
