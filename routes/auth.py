from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from models.db import get_db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, role FROM users WHERE email=%s", (email,))
    user = cur.fetchone()
    cur.close()
    conn.close()

    if not user:
        return jsonify({"error": "User not found"}), 404

    token = create_access_token(identity={"id": user[0], "role": user[1]})
    return jsonify({"token": token})
