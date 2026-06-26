"""
Recipe App - Main Entry Point
==============================
Cara menjalankan:
    pip install mysql-connector-python
    python main.py

Pastikan:
1. MySQL/MariaDB sudah berjalan
2. Sudah import recipe_app_database.sql ke database
3. Sesuaikan config/database.py dengan kredensial MySQL kamu
"""

import sys
import tkinter as tk
from tkinter import messagebox

# Tambahkan root folder ke sys.path agar import antar modul bisa berjalan
sys.path.insert(0, ".")

from config.database        import test_connection
from views.login_view       import LoginView
from views.dashboard_view   import DashboardView
from controllers.auth_controller   import AuthController
from controllers.recipe_controller import RecipeController


class AppController:
    """
    Pengendali utama aplikasi.
    Bertanggung jawab mengganti halaman (frame) aktif.
    """

    def __init__(self, root: tk.Tk):
        self.root        = root
        self.root.title("Recipe App")
        self.root.geometry("900x600")
        self.root.resizable(True, True)
        self.current_user = None
        self.current_frame = None

        self._check_db_connection()
        self.show_login()

    # ── DB Check ─────────────────────────────────────────────
    def _check_db_connection(self):
        ok, msg = test_connection()
        if not ok:
            messagebox.showerror(
                "Koneksi Database Gagal",
                f"{msg}\n\nPastikan MySQL/MariaDB berjalan dan "
                "konfigurasi di config/database.py sudah benar."
            )

    # ── Page Navigation ──────────────────────────────────────
    def _switch_frame(self, new_frame: tk.Frame):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = new_frame
        self.current_frame.pack(fill="both", expand=True)

    def show_login(self):
        view = LoginView(self.root)
        AuthController(view, app_controller=self)
        self._switch_frame(view)

    def show_dashboard(self, user: dict):
        view = DashboardView(self.root)
        RecipeController(view, user=user, app_controller=self)
        self._switch_frame(view)

    # ── Callbacks dari Controller ─────────────────────────────
    def on_login_success(self, user: dict):
        self.current_user = user
        self.show_dashboard(user)

    def on_logout(self):
        self.current_user = None
        self.show_login()


# ── Run ───────────────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app  = AppController(root)
    root.mainloop()
