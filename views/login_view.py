import tkinter as tk
from tkinter import ttk, messagebox


class LoginView(tk.Frame):
    """
    Halaman Login & Register dalam satu frame dengan Tab.
    Controller di-inject melalui set_controller().
    """

    def __init__(self, parent):
        super().__init__(parent, bg="#f5f5f5")
        self.controller = None
        self.notebook   = None
        self._build_ui()

    def set_controller(self, controller):
        self.controller = controller

    # ── UI ──────────────────────────────────────────────────
    def _build_ui(self):
        tk.Label(self, text="🍳 Recipe App", font=("Helvetica", 22, "bold"),
                 bg="#f5f5f5", fg="#e07b39").pack(pady=(30, 10))

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(padx=40, pady=10, fill="both", expand=True)

        # Tab Login
        login_frame = tk.Frame(self.notebook, bg="#ffffff", padx=20, pady=20)
        self.notebook.add(login_frame, text="  Login  ")
        self._build_login_tab(login_frame)

        # Tab Register — pakai Canvas agar bisa scroll
        reg_outer = tk.Frame(self.notebook, bg="#ffffff")
        self.notebook.add(reg_outer, text="  Register  ")
        self._build_register_tab(reg_outer)

    # ── Tab Login ────────────────────────────────────────────
    def _build_login_tab(self, parent):
        self.login_email    = self._label_entry(parent, "Email")
        self.login_password = self._label_entry(parent, "Password", show="*")

        tk.Button(parent, text="Login", bg="#e07b39", fg="white",
                  font=("Helvetica", 11, "bold"), relief="flat",
                  cursor="hand2", command=self._on_login
                  ).pack(fill="x", pady=(20, 0), ipady=6)

        tk.Label(parent, text="Belum punya akun? Klik tab Register di atas.",
                 font=("Helvetica", 9), bg="#ffffff", fg="#888888"
                 ).pack(pady=(10, 0))

    # ── Tab Register (dengan scroll) ─────────────────────────
    def _build_register_tab(self, outer):
        canvas = tk.Canvas(outer, bg="#ffffff", highlightthickness=0)
        sb = ttk.Scrollbar(outer, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=sb.set)

        sb.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        inner = tk.Frame(canvas, bg="#ffffff", padx=20, pady=16)
        win_id = canvas.create_window((0, 0), window=inner, anchor="nw")

        def _resize(e):
            canvas.itemconfig(win_id, width=e.width)
        canvas.bind("<Configure>", _resize)

        inner.bind("<Configure>",
                   lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        def _scroll(e):
            canvas.yview_scroll(int(-1 * (e.delta / 120)), "units")
        canvas.bind_all("<MouseWheel>", _scroll)

        # ── Field-field register ──────────────────────────────
        self.reg_name     = self._label_entry(inner, "Nama Lengkap *")
        self.reg_username = self._label_entry(inner, "Username * (tanpa spasi)")
        self.reg_email    = self._label_entry(inner, "Email *")
        self.reg_phone    = self._label_entry(inner, "No. HP (opsional)")
        self.reg_password = self._label_entry(inner, "Password * (min. 6 karakter)", show="*")
        self.reg_confirm  = self._label_entry(inner, "Konfirmasi Password *", show="*")
        self.reg_bio      = self._label_entry(inner, "Bio (opsional)")

        tk.Label(inner, text="* wajib diisi", font=("Helvetica", 8),
                 bg="#ffffff", fg="#aaaaaa").pack(anchor="w", pady=(4, 0))

        tk.Button(inner, text="Daftar Sekarang", bg="#e07b39", fg="white",
                  font=("Helvetica", 11, "bold"), relief="flat",
                  cursor="hand2", command=self._on_register
                  ).pack(fill="x", pady=(16, 4), ipady=6)

        tk.Label(inner, text="Sudah punya akun? Klik tab Login di atas.",
                 font=("Helvetica", 9), bg="#ffffff", fg="#888888"
                 ).pack(pady=(0, 16))

    # ── Helper ───────────────────────────────────────────────
    def _label_entry(self, parent, label_text, show=None):
        tk.Label(parent, text=label_text, bg="#ffffff",
                 font=("Helvetica", 10)).pack(anchor="w", pady=(8, 0))
        entry = tk.Entry(parent, font=("Helvetica", 11), relief="solid",
                         bd=1, show=show)
        entry.pack(fill="x", ipady=4)
        return entry

    # ── Dipanggil dari controller ─────────────────────────────
    def clear_register_form(self):
        """Kosongkan semua field register setelah berhasil daftar."""
        for field in [self.reg_name, self.reg_username, self.reg_email,
                      self.reg_phone, self.reg_password, self.reg_confirm,
                      self.reg_bio]:
            field.delete(0, "end")

    def switch_to_login_tab(self):
        """Pindah otomatis ke tab Login setelah register berhasil."""
        if self.notebook:
            self.notebook.select(0)

    def show_error(self, msg):
        messagebox.showerror("Error", msg)

    def show_info(self, msg):
        messagebox.showinfo("Info", msg)

    # ── Events ───────────────────────────────────────────────
    def _on_login(self):
        if self.controller:
            self.controller.login(
                self.login_email.get().strip(),
                self.login_password.get()
            )

    def _on_register(self):
        if self.controller:
            self.controller.register(
                name=self.reg_name.get().strip(),
                username=self.reg_username.get().strip(),
                email=self.reg_email.get().strip(),
                password=self.reg_password.get(),
                confirm_password=self.reg_confirm.get(),
                phone=self.reg_phone.get().strip(),
                bio=self.reg_bio.get().strip()
            )