import hashlib
from models.base_model import BaseModel


def hash_password(password: str) -> str:
    """Hash password menggunakan SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()


class UserModel(BaseModel):

    # ---------- CREATE ----------
    @staticmethod
    def register(name, username, email, password, bio="", phone=""):
        hashed = hash_password(password)
        query = """
            INSERT INTO users (name, username, bio, phone, email, password)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        return UserModel.execute_query(query, (name, username, bio, phone, email, hashed))

    # ---------- READ ----------
    @staticmethod
    def login(email, password):
        """Return data user jika email & password cocok, else None."""
        hashed = hash_password(password)
        query = "SELECT * FROM users WHERE email = %s AND password = %s"
        rows = UserModel.execute_query(query, (email, hashed), fetch=True)
        return rows[0] if rows else None

    @staticmethod
    def get_by_id(user_id):
        query = "SELECT * FROM users WHERE id = %s"
        rows = UserModel.execute_query(query, (user_id,), fetch=True)
        return rows[0] if rows else None

    @staticmethod
    def get_by_email(email):
        """Cek apakah email sudah terdaftar."""
        rows = UserModel.execute_query(
            "SELECT id FROM users WHERE email = %s", (email,), fetch=True
        )
        return rows[0] if rows else None

    @staticmethod
    def get_by_username(username):
        """Cek apakah username sudah dipakai."""
        rows = UserModel.execute_query(
            "SELECT id FROM users WHERE username = %s", (username,), fetch=True
        )
        return rows[0] if rows else None

    @staticmethod
    def get_all():
        return UserModel.execute_query("SELECT * FROM users", fetch=True)

    # ---------- UPDATE ----------
    @staticmethod
    def update_profile(user_id, name, bio, phone):
        query = "UPDATE users SET name=%s, bio=%s, phone=%s WHERE id=%s"
        UserModel.execute_query(query, (name, bio, phone, user_id))

    # ---------- DELETE ----------
    @staticmethod
    def delete(user_id):
        UserModel.execute_query("DELETE FROM users WHERE id=%s", (user_id,))