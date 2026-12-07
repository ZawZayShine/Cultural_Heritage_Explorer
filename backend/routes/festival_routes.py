from flask import Blueprint, jsonify
from backend.database import get_db_connection

festival_bp = Blueprint("festival", __name__)

@festival_bp.route("/ethnic-groups/<int:group_id>/festivals")
def get_festivals(group_id):

    conn = get_db_connection()

    if conn is None:
        return jsonify({"error": "Database connection failed"}), 500

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT *
        FROM festivals
        WHERE ethnic_group_id = %s
        """,
        (group_id,)
    )

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)

@festival_bp.route("/festivals/<int:festival_id>/timeline")
def get_festival_timeline(festival_id):

    conn = get_db_connection()

    if conn is None:
        return jsonify({"error": "Database connection failed"}), 500

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT *
        FROM festival_timeline
        WHERE festival_id = %s
        ORDER BY step_order ASC
        """,
        (festival_id,)
    )

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)

@festival_bp.route("/ethnic-groups/<int:group_id>/clothing")
def get_clothing(group_id):

    conn = get_db_connection()

    if conn is None:
        return jsonify({"error": "Database connection failed"}), 500

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT *
        FROM clothing
        WHERE ethnic_group_id = %s
        """,
        (group_id,)
    )

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)

@festival_bp.route("/ethnic-groups/<int:group_id>/traditions")
def get_traditions(group_id):

    conn = get_db_connection()

    if conn is None:
        return jsonify({"error": "Database connection failed"}), 500

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT *
        FROM traditions
        WHERE ethnic_group_id = %s
        """,
        (group_id,)
    )

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)