import tkinter as tk
from tkinter import ttk


class RecipeDetailView(tk.Toplevel):
    """
    Popup untuk menampilkan detail lengkap sebuah resep:
    - Info dasar (kategori, waktu, porsi, kalori, kesulitan)
    - Bahan-bahan
    - Langkah memasak
    """

    def __init__(self, parent, recipe: dict, ingredients: list, steps: list):
        super().__init__(parent)
        self.recipe      = recipe
        self.ingredients = ingredients
        self.steps       = steps

        self.title(f"Detail Resep — {recipe.get('title', '')}")
        self.geometry("580x640")
        self.resizable(False, True)
        self.grab_set()
        self._build_ui()

    # ── UI ──────────────────────────────────────────────────
    def _build_ui(self):
        # ── Canvas + Scrollbar agar konten panjang bisa di-scroll
        canvas = tk.Canvas(self, bg="#ffffff", highlightthickness=0)
        sb = ttk.Scrollbar(self, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=sb.set)

        sb.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        inner = tk.Frame(canvas, bg="#ffffff", padx=24, pady=16)
        win_id = canvas.create_window((0, 0), window=inner, anchor="nw")

        # Sesuaikan lebar inner frame dengan canvas
        def _on_canvas_resize(event):
            canvas.itemconfig(win_id, width=event.width)
        canvas.bind("<Configure>", _on_canvas_resize)

        inner.bind("<Configure>",
                   lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        # Scroll dengan mouse wheel
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)

        r = self.recipe

        # ── Header: Judul ──────────────────────────────────
        tk.Label(inner, text=r.get("title", "-"),
                 font=("Helvetica", 18, "bold"),
                 bg="#ffffff", fg="#e07b39",
                 wraplength=520, justify="left"
                 ).pack(anchor="w", pady=(0, 4))

        tk.Label(inner, text=f"oleh {r.get('username', '-')}  •  {r.get('category_name', '-')}",
                 font=("Helvetica", 10, "italic"),
                 bg="#ffffff", fg="#888888"
                 ).pack(anchor="w", pady=(0, 12))

        ttk.Separator(inner, orient="horizontal").pack(fill="x", pady=(0, 12))

        # ── Info Singkat (badge row) ────────────────────────
        info_frame = tk.Frame(inner, bg="#ffffff")
        info_frame.pack(anchor="w", pady=(0, 16))

        badges = [
            ("⏱", f"{r.get('cooking_time', '-')} mnt", "#3498db"),
            ("🍽", f"{r.get('portion', '-')} porsi",    "#27ae60"),
            ("🔥", f"{r.get('calorie', '-')} kkal",     "#e67e22"),
            ("📊", r.get("difficulty", "-"),             "#9b59b6"),
        ]
        for icon, val, color in badges:
            badge = tk.Frame(info_frame, bg=color, padx=10, pady=4)
            badge.pack(side="left", padx=(0, 8))
            tk.Label(badge, text=f"{icon} {val}",
                     font=("Helvetica", 9, "bold"),
                     bg=color, fg="white").pack()

        # ── Bahan-Bahan ─────────────────────────────────────
        self._section_title(inner, "🧂 Bahan-Bahan")

        if self.ingredients:
            ing_frame = tk.Frame(inner, bg="#f9f9f9", padx=12, pady=8,
                                 relief="solid", bd=1)
            ing_frame.pack(fill="x", pady=(0, 16))

            for i, ing in enumerate(self.ingredients):
                name   = ing.get("name", "-")
                amount = ing.get("amount", "")
                unit   = ing.get("unit", "")
                qty    = f"{amount} {unit}".strip() if (amount or unit) else "-"

                row_bg = "#ffffff" if i % 2 == 0 else "#f2f2f2"
                row = tk.Frame(ing_frame, bg=row_bg)
                row.pack(fill="x")

                tk.Label(row, text=f"• {name}",
                         font=("Helvetica", 10), bg=row_bg,
                         anchor="w", width=28
                         ).pack(side="left", padx=(4, 0), pady=2)
                tk.Label(row, text=qty,
                         font=("Helvetica", 10), bg=row_bg,
                         fg="#555555", anchor="w"
                         ).pack(side="left", padx=8, pady=2)
        else:
            tk.Label(inner, text="Tidak ada data bahan.",
                     font=("Helvetica", 10), fg="#aaaaaa", bg="#ffffff"
                     ).pack(anchor="w", pady=(0, 16))

        # ── Langkah Memasak ──────────────────────────────────
        self._section_title(inner, "👨‍🍳 Cara Memasak")

        if self.steps:
            for step in sorted(self.steps, key=lambda s: s.get("step_number", 0)):
                num  = step.get("step_number", "?")
                desc = step.get("description", "")

                step_frame = tk.Frame(inner, bg="#ffffff", pady=6)
                step_frame.pack(fill="x")

                # Nomor langkah (lingkaran)
                circle = tk.Label(step_frame,
                                  text=str(num),
                                  font=("Helvetica", 10, "bold"),
                                  bg="#e07b39", fg="white",
                                  width=3, relief="flat")
                circle.pack(side="left", anchor="n", padx=(0, 10))

                tk.Label(step_frame, text=desc,
                         font=("Helvetica", 10), bg="#ffffff",
                         anchor="nw", justify="left",
                         wraplength=460
                         ).pack(side="left", fill="x", expand=True)

                ttk.Separator(inner, orient="horizontal").pack(fill="x", pady=2)
        else:
            tk.Label(inner, text="Tidak ada data langkah memasak.",
                     font=("Helvetica", 10), fg="#aaaaaa", bg="#ffffff"
                     ).pack(anchor="w", pady=(0, 16))

        # ── Tutup ────────────────────────────────────────────
        tk.Button(inner, text="✖ Tutup",
                  bg="#95a5a6", fg="white",
                  font=("Helvetica", 10), relief="flat", cursor="hand2",
                  command=self.destroy, padx=16, pady=6
                  ).pack(pady=(20, 8))

    def _section_title(self, parent, text):
        tk.Label(parent, text=text,
                 font=("Helvetica", 13, "bold"),
                 bg="#ffffff", fg="#333333"
                 ).pack(anchor="w", pady=(0, 6))