import tkinter as tk
from tkinter import ttk, messagebox


class RecipeFormView(tk.Toplevel):
    """
    Dialog untuk tambah / edit resep.
    Termasuk input bahan & langkah memasak.
    """

    def __init__(self, parent, categories: list, on_save_callback, recipe_data=None):
        super().__init__(parent)
        self.categories      = categories        # list dict {id, name}
        self.on_save         = on_save_callback  # dipanggil saat tombol Simpan diklik
        self.recipe_data     = recipe_data       # None = tambah baru
        self.ingredients     = []                # list tuple (name, amount, unit)
        self.steps           = []                # list string

        self.title("Tambah Resep" if not recipe_data else "Edit Resep")
        self.geometry("620x700")
        self.resizable(False, True)
        self.grab_set()
        self._build_ui()

        if recipe_data:
            self._fill_form(recipe_data)

    # ── UI ──────────────────────────────────────────────────
    def _build_ui(self):
        canvas = tk.Canvas(self)
        sb     = ttk.Scrollbar(self, orient="vertical", command=canvas.yview)
        self.scroll_frame = tk.Frame(canvas, padx=20, pady=10)

        self.scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        f = self.scroll_frame  # shorthand

        # ─ Info Dasar ─
        tk.Label(f, text="Info Dasar Resep", font=("Helvetica", 12, "bold")).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 8))

        self._field(f, "Judul Resep",  1); self.ent_title = self._entry(f, 1)
        self._field(f, "Kategori",     2)
        self.cat_var = tk.StringVar()
        cat_names    = [c["name"] for c in self.categories]
        ttk.Combobox(f, textvariable=self.cat_var, values=cat_names,
                     state="readonly").grid(row=2, column=1, sticky="ew", pady=3)

        self._field(f, "Waktu Masak (mnt)", 3); self.ent_time  = self._entry(f, 3)
        self._field(f, "Porsi",              4); self.ent_portion = self._entry(f, 4)
        self._field(f, "Kalori",             5); self.ent_calorie = self._entry(f, 5)
        self._field(f, "Kesulitan",          6)
        self.diff_var = tk.StringVar(value="easy")
        ttk.Combobox(f, textvariable=self.diff_var,
                     values=["easy", "medium", "hard"],
                     state="readonly").grid(row=6, column=1, sticky="ew", pady=3)

        # ─ Bahan ─
        tk.Label(f, text="Bahan-Bahan", font=("Helvetica", 12, "bold")).grid(
            row=7, column=0, columnspan=2, sticky="w", pady=(16, 4))

        ing_frame = tk.Frame(f)
        ing_frame.grid(row=8, column=0, columnspan=2, sticky="ew")
        tk.Label(ing_frame, text="Nama", width=18, anchor="w").grid(row=0, column=0)
        tk.Label(ing_frame, text="Jumlah", width=10, anchor="w").grid(row=0, column=1)
        tk.Label(ing_frame, text="Satuan", width=10, anchor="w").grid(row=0, column=2)

        self.ing_name   = tk.Entry(ing_frame, width=18)
        self.ing_amount = tk.Entry(ing_frame, width=10)
        self.ing_unit   = tk.Entry(ing_frame, width=10)
        self.ing_name.grid(row=1, column=0, padx=2)
        self.ing_amount.grid(row=1, column=1, padx=2)
        self.ing_unit.grid(row=1, column=2, padx=2)
        tk.Button(ing_frame, text="+ Tambah", command=self._add_ingredient,
                  bg="#27ae60", fg="white", relief="flat").grid(row=1, column=3, padx=4)

        self.ing_list = tk.Listbox(f, height=5, width=60)
        self.ing_list.grid(row=9, column=0, columnspan=2, sticky="ew", pady=4)
        tk.Button(f, text="Hapus Bahan Terpilih", command=self._remove_ingredient,
                  fg="red", relief="flat").grid(row=10, column=0, columnspan=2, sticky="w")

        # ─ Langkah ─
        tk.Label(f, text="Langkah Memasak", font=("Helvetica", 12, "bold")).grid(
            row=11, column=0, columnspan=2, sticky="w", pady=(16, 4))

        self.step_entry = tk.Entry(f, width=50)
        self.step_entry.grid(row=12, column=0, sticky="ew", pady=3)
        tk.Button(f, text="+ Tambah", command=self._add_step,
                  bg="#27ae60", fg="white", relief="flat").grid(row=12, column=1, padx=4)

        self.step_list = tk.Listbox(f, height=5, width=60)
        self.step_list.grid(row=13, column=0, columnspan=2, sticky="ew", pady=4)
        tk.Button(f, text="Hapus Langkah Terpilih", command=self._remove_step,
                  fg="red", relief="flat").grid(row=14, column=0, columnspan=2, sticky="w")

        # ─ Simpan ─
        tk.Button(f, text="💾 Simpan Resep", bg="#e07b39", fg="white",
                  font=("Helvetica", 11, "bold"), relief="flat",
                  command=self._on_save).grid(row=15, column=0, columnspan=2,
                                              sticky="ew", pady=(20, 10), ipady=6)

        f.columnconfigure(1, weight=1)

    def _field(self, parent, text, row):
        tk.Label(parent, text=text, anchor="w").grid(row=row, column=0, sticky="w", pady=3)

    def _entry(self, parent, row):
        e = tk.Entry(parent, relief="solid", bd=1)
        e.grid(row=row, column=1, sticky="ew", pady=3)
        return e

    # ── Fill form saat edit ──────────────────────────────────
    def _fill_form(self, data):
        self.ent_title.insert(0, data.get("title", ""))
        self.ent_time.insert(0, data.get("cooking_time", ""))
        self.ent_portion.insert(0, data.get("portion", ""))
        self.ent_calorie.insert(0, data.get("calorie", ""))
        self.diff_var.set(data.get("difficulty", "easy"))
        cat_name = data.get("category_name", "")
        if cat_name:
            self.cat_var.set(cat_name)

    # ── Ingredient helpers ───────────────────────────────────
    def _add_ingredient(self):
        name   = self.ing_name.get().strip()
        amount = self.ing_amount.get().strip()
        unit   = self.ing_unit.get().strip()
        if not name:
            return
        self.ingredients.append((name, amount, unit))
        self.ing_list.insert("end", f"{name}  {amount} {unit}")
        self.ing_name.delete(0, "end")
        self.ing_amount.delete(0, "end")
        self.ing_unit.delete(0, "end")

    def _remove_ingredient(self):
        sel = self.ing_list.curselection()
        if sel:
            idx = sel[0]
            self.ing_list.delete(idx)
            self.ingredients.pop(idx)

    # ── Step helpers ─────────────────────────────────────────
    def _add_step(self):
        step = self.step_entry.get().strip()
        if not step:
            return
        self.steps.append(step)
        self.step_list.insert("end", f"{len(self.steps)}. {step}")
        self.step_entry.delete(0, "end")

    def _remove_step(self):
        sel = self.step_list.curselection()
        if sel:
            idx = sel[0]
            self.step_list.delete(idx)
            self.steps.pop(idx)
            # refresh nomor urut
            self.step_list.delete(0, "end")
            for i, s in enumerate(self.steps, 1):
                self.step_list.insert("end", f"{i}. {s}")

    # ── Save ─────────────────────────────────────────────────
    def _get_cat_id(self):
        name = self.cat_var.get()
        for c in self.categories:
            if c["name"] == name:
                return c["id"]
        return None

    def _on_save(self):
        data = {
            "title":       self.ent_title.get().strip(),
            "category_id": self._get_cat_id(),
            "cooking_time":self.ent_time.get().strip() or None,
            "portion":     self.ent_portion.get().strip() or None,
            "calorie":     self.ent_calorie.get().strip() or None,
            "difficulty":  self.diff_var.get(),
            "ingredients": self.ingredients,
            "steps":       self.steps,
        }
        if not data["title"]:
            messagebox.showerror("Error", "Judul resep wajib diisi!", parent=self)
            return
        if not data["category_id"]:
            messagebox.showerror("Error", "Pilih kategori!", parent=self)
            return
        self.on_save(data)
        self.destroy()
