import tkinter as tk
from tkinter import ttk, messagebox


class DashboardView(tk.Frame):
    """
    Halaman utama setelah login:
    - Daftar resep (Treeview)
    - Tombol Tambah, Edit, Hapus, Cari, Lihat Detail, Favorit, Logout
    """

    def __init__(self, parent):
        super().__init__(parent, bg="#f5f5f5")
        self.controller = None
        self._build_ui()

    def set_controller(self, controller):
        self.controller = controller

    # ── UI ──────────────────────────────────────────────────
    def _build_ui(self):
        # Header bar
        header = tk.Frame(self, bg="#e07b39", pady=10)
        header.pack(fill="x")

        tk.Label(header, text="🍳 Recipe App", font=("Helvetica", 16, "bold"),
                 bg="#e07b39", fg="white").pack(side="left", padx=20)

        self.lbl_user = tk.Label(header, text="", font=("Helvetica", 10),
                                 bg="#e07b39", fg="white")
        self.lbl_user.pack(side="left", padx=10)

        tk.Button(header, text="Logout", bg="#c0392b", fg="white",
                  font=("Helvetica", 9), relief="flat", cursor="hand2",
                  command=self._on_logout).pack(side="right", padx=20)

        # Search bar
        search_frame = tk.Frame(self, bg="#f5f5f5", pady=10)
        search_frame.pack(fill="x", padx=20)

        self.search_var = tk.StringVar()
        tk.Entry(search_frame, textvariable=self.search_var,
                 font=("Helvetica", 11), relief="solid", bd=1
                 ).pack(side="left", fill="x", expand=True, ipady=4)

        tk.Button(search_frame, text="Cari", bg="#e07b39", fg="white",
                  relief="flat", cursor="hand2",
                  command=self._on_search).pack(side="left", padx=(8, 0), ipady=4, ipadx=10)

        tk.Button(search_frame, text="Reset", relief="flat", cursor="hand2",
                  command=self._on_reset_search).pack(side="left", padx=(4, 0), ipady=4, ipadx=6)

        # Treeview + Scrollbar dalam satu frame
        tree_frame = tk.Frame(self)
        tree_frame.pack(fill="both", expand=True, padx=20, pady=5)

        cols = ("ID", "Judul", "Kategori", "Waktu (mnt)", "Porsi", "Kalori", "Kesulitan", "Oleh")
        self.tree = ttk.Treeview(tree_frame, columns=cols, show="headings", height=15)
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")
        self.tree.column("Judul", width=200, anchor="w")

        sb_y = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        sb_y.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=sb_y.set)

        sb_x = ttk.Scrollbar(tree_frame, orient="horizontal", command=self.tree.xview)
        sb_x.pack(side="bottom", fill="x")
        self.tree.configure(xscrollcommand=sb_x.set)

        self.tree.pack(side="left", fill="both", expand=True)

        # Double-click untuk lihat detail langsung
        self.tree.bind("<Double-1>", lambda e: self._on_view_detail())

        # Hint teks
        tk.Label(self, text="💡 Double-click baris untuk lihat detail resep",
                 font=("Helvetica", 8), bg="#f5f5f5", fg="#aaaaaa"
                 ).pack(anchor="w", padx=22)

        # Tombol aksi
        btn_frame = tk.Frame(self, bg="#f5f5f5", pady=10)
        btn_frame.pack()

        for text, cmd, color in [
            ("🔍 Lihat Detail",   self._on_view_detail,  "#16a085"),
            ("➕ Tambah Resep",   self._on_add,          "#27ae60"),
            ("✏️ Edit Resep",     self._on_edit,         "#2980b9"),
            ("🗑 Hapus Resep",    self._on_delete,       "#c0392b"),
            ("⭐ Toggle Favorit", self._on_toggle_fav,   "#f39c12"),
            ("📋 Favorit Saya",   self._on_show_favs,    "#8e44ad"),
        ]:
            tk.Button(btn_frame, text=text, bg=color, fg="white",
                      font=("Helvetica", 10), relief="flat", cursor="hand2",
                      command=cmd, padx=10, pady=6).pack(side="left", padx=4)

    # ── Helper ──────────────────────────────────────────────
    def set_user_label(self, username):
        self.lbl_user.config(text=f"Halo, {username} 👋")

    def load_recipes(self, recipes: list):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for r in recipes:
            self.tree.insert("", "end", values=(
                r["id"], r["title"], r["category_name"],
                r.get("cooking_time", "-"), r.get("portion", "-"),
                r.get("calorie", "-"), r.get("difficulty", "-"),
                r.get("username", "-")
            ))

    def get_selected_id(self):
        selected = self.tree.selection()
        if not selected:
            return None
        return self.tree.item(selected[0])["values"][0]

    def show_error(self, msg): messagebox.showerror("Error", msg)
    def show_info(self, msg):  messagebox.showinfo("Info", msg)
    def confirm(self, msg):    return messagebox.askyesno("Konfirmasi", msg)

    # ── Events ──────────────────────────────────────────────
    def _on_logout(self):
        if self.controller: self.controller.logout()

    def _on_search(self):
        if self.controller: self.controller.search(self.search_var.get())

    def _on_reset_search(self):
        self.search_var.set("")
        if self.controller: self.controller.load_recipes()

    def _on_view_detail(self):
        rid = self.get_selected_id()
        if not rid:
            self.show_error("Pilih resep terlebih dahulu!")
            return
        if self.controller: self.controller.view_recipe(rid)

    def _on_add(self):
        if self.controller: self.controller.open_recipe_form()

    def _on_edit(self):
        rid = self.get_selected_id()
        if not rid:
            self.show_error("Pilih resep terlebih dahulu!")
            return
        if self.controller: self.controller.open_recipe_form(recipe_id=rid)

    def _on_delete(self):
        rid = self.get_selected_id()
        if not rid:
            self.show_error("Pilih resep terlebih dahulu!")
            return
        if self.confirm("Hapus resep ini?"):
            if self.controller: self.controller.delete_recipe(rid)

    def _on_toggle_fav(self):
        rid = self.get_selected_id()
        if not rid:
            self.show_error("Pilih resep terlebih dahulu!")
            return
        if self.controller: self.controller.toggle_favorite(rid)

    def _on_show_favs(self):
        if self.controller: self.controller.show_favorites()