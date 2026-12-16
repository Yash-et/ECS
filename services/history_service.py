from database.database import get_connection
class HistoryService:

    @staticmethod
    def save(expression: str, result, source: str = "Scientific"):
        conn = get_connection()

        try:
            conn.execute(
                """
                INSERT INTO history(expression, result, source)
                VALUES (?, ?, ?)
                """,
                (expression, str(result), source),
            )
            conn.commit()
        finally:
            conn.close()

    @staticmethod
    def get_all(
        search=None,
        source=None,
        start_date=None,
        end_date=None,
    ):
        query = """
            SELECT id, expression, result, timestamp, source
            FROM history
            WHERE 1=1
        """

        params = []

        if search:
            query += """
                AND (expression LIKE ? OR result LIKE ?)
            """
            pattern = f"%{search}%"
            params.extend([pattern, pattern])

        if source and source != "All":
            query += " AND source = ?"
            params.append(source)

        if start_date:
            query += " AND DATE(timestamp) >= DATE(?)"
            params.append(str(start_date))

        if end_date:
            query += " AND DATE(timestamp) <= DATE(?)"
            params.append(str(end_date))

        query += " ORDER BY id DESC"

        conn = get_connection()

        try:
            return conn.execute(query, params).fetchall()
        finally:
            conn.close()

    @staticmethod
    def delete(entry_id: int):
        conn = get_connection()

        try:
            cursor = conn.execute(
                "DELETE FROM history WHERE id = ?",
                (entry_id,),
            )
            conn.commit()
            return cursor.rowcount
        finally:
            conn.close()

    @staticmethod
    def clear():
        conn = get_connection()

        try:
            cursor = conn.execute("DELETE FROM history")
            conn.commit()
            return cursor.rowcount
        finally:
            conn.close()
