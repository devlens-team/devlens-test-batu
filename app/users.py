import sqlite3


def get_user(conn: sqlite3.Connection, user_id: int):
    query = "SELECT id, name FROM users WHERE id = ?"
    return conn.execute(query, (user_id,)).fetchone()
