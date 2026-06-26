import re
from models.user_model import UserModel


class AuthController:
    """
    Menghubungkan LoginView dengan UserModel.
    app_controller = referensi ke AppController untuk ganti halaman.
    """

    def __init__(self, view, app_controller):
        self.view = view
        self.app  = app_controller
        self.view.set_controller(self)

    # ── Login ────────────────────────────────────────────────
    def login(self, email, password):
        if not email or not password:
            self.view.show_error("Email dan password wajib diisi!")
            return
        try:
            user = UserModel.login(email, password)
            if user:
                self.app.on_login_success(user)
            else:
                self.view.show_error("Email atau password salah.")
        except Exception as e:
            self.view.show_error(f"Gagal login: {e}")

    # ── Register ─────────────────────────────────────────────
    def register(self, name, username, email, password, confirm_password, phone="", bio=""):
        # 1. Cek field wajib
        if not all([name, username, email, password, confirm_password]):
            self.view.show_error("Nama, username, email, password, dan konfirmasi password wajib diisi!")
            return

        # 2. Validasi format email
        email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w{2,}$'
        if not re.match(email_pattern, email):
            self.view.show_error("Format email tidak valid!\nContoh: nama@domain.com")
            return

        # 3. Panjang password minimal 6 karakter
        if len(password) < 6:
            self.view.show_error("Password minimal 6 karakter!")
            return

        # 4. Konfirmasi password harus cocok
        if password != confirm_password:
            self.view.show_error("Password dan konfirmasi password tidak cocok!")
            return

        # 5. Username tidak boleh mengandung spasi
        if " " in username:
            self.view.show_error("Username tidak boleh mengandung spasi!")
            return

        try:
            # Cek apakah email sudah terdaftar
            existing = UserModel.get_by_email(email)
            if existing:
                self.view.show_error("Email sudah terdaftar! Gunakan email lain.")
                return

            # Cek apakah username sudah dipakai
            existing_uname = UserModel.get_by_username(username)
            if existing_uname:
                self.view.show_error("Username sudah dipakai! Pilih username lain.")
                return

            UserModel.register(name, username, email, password, bio, phone)
            self.view.show_info("Registrasi berhasil! Silakan login dengan akun baru kamu.")
            self.view.clear_register_form()   # kosongkan form setelah berhasil
            self.view.switch_to_login_tab()   # pindah otomatis ke tab Login

        except Exception as e:
            self.view.show_error(f"Gagal registrasi: {e}")