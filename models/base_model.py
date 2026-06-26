from config.database import get_connection


class BaseModel:
    """
    Base class untuk semua model.
    Menyediakan helper execute_query agar tidak perlu
    buka/tutup koneksi secara manual di tiap model.
    """

    @staticmethod
    def execute_query(query: str, params: tuple = (), fetch: bool = False):
        """
        Jalankan query ke database.

        Args:
            query  : string SQL
            params : tuple parameter (gunakan %s sebagai placeholder)
            fetch  : True  → kembalikan semua baris hasil SELECT
                     False → kembalikan lastrowid (untuk INSERT/UPDATE/DELETE)

        Returns:
            list[dict] jika fetch=True, int (lastrowid) jika fetch=False
        """
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(query, params)
            if fetch:
                result = cursor.fetchall()
                return result
            else:
                conn.commit()
                return cursor.lastrowid
        finally:
            cursor.close()
            conn.close()
