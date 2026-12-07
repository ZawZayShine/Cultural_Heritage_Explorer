from flask import Blueprint, jsonify, request
from backend.database import get_db_connection

ethnic_bp = Blueprint("ethnic", __name__)

@ethnic_bp.route("/ethnic-groups", methods=["GET"])
def get_ethnic_groups():

    search = request.args.get("search", "")

    conn = get_db_connection()

    if conn is None:
        return jsonify({"error": "Database connection failed"}), 500

    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT *
        FROM ethnic_groups
        WHERE name LIKE %s
    """

    cursor.execute(query, (f"%{search}%",))

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)

@ethnic_bp.route("/ethnic-groups/<int:group_id>", methods=["GET"])
def get_ethnic_group(group_id):

    conn = get_db_connection()

    if conn is None:
        return jsonify({"error": "Database connection failed"}), 500

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM ethnic_groups WHERE id = %s",
        (group_id,)
    )

    data = cursor.fetchone()

    cursor.close()
    conn.close()

    if data is None:
        return jsonify({"message": "Ethnic group not found"}), 404

    return jsonify(data)