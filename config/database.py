import mysql.connector
from mysql.connector import Error

# ============================================================
# KONFIGURASI DATABASE
# Ganti sesuai pengaturan MySQL/MariaDB kamu
# ============================================================
DB_CONFIG = {
    "host":     "localhost",
    "port":     3306,
    "user":     "root",       # ganti dengan username MySQL kamu
    "password": "",           # ganti dengan password MySQL kamu
    "database": "recipe_app"
}


def get_connection():
    """Membuat dan mengembalikan koneksi ke database."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        if conn.is_connected():
            return conn
    except Error as e:
        raise ConnectionError(f"Gagal konek ke database: {e}")


def test_connection():
    """Tes koneksi database. Return (True, pesan) atau (False, pesan)."""
    try:
        conn = get_connection()
        conn.close()
        return True, "Koneksi berhasil!"
    except ConnectionError as e:
        return False, str(e)
