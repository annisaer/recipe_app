from models.recipe_model    import RecipeModel, IngredientModel, StepModel
from models.other_models    import CategoryModel, FavoriteModel
from views.recipe_form_view    import RecipeFormView
from views.recipe_detail_view  import RecipeDetailView   # ← BARU


class RecipeController:

    def __init__(self, view, user: dict, app_controller):
        self.view = view
        self.user = user
        self.app  = app_controller
        self.view.set_controller(self)
        self.view.set_user_label(user["username"])
        self.load_recipes()

    # ── Recipe CRUD ─────────────────────────────────────────
    def load_recipes(self):
        try:
            recipes = RecipeModel.get_all()
            self.view.load_recipes(recipes)
        except Exception as e:
            self.view.show_error(f"Gagal memuat resep: {e}")

    def search(self, keyword):
        try:
            recipes = RecipeModel.search(keyword)
            self.view.load_recipes(recipes)
        except Exception as e:
            self.view.show_error(f"Gagal mencari: {e}")

    # ── BARU: Lihat Detail Resep ─────────────────────────────
    def view_recipe(self, recipe_id):
        """Buka popup detail resep lengkap dengan bahan & langkah."""
        try:
            recipe      = RecipeModel.get_by_id(recipe_id)
            ingredients = IngredientModel.get_by_recipe(recipe_id)
            steps       = StepModel.get_by_recipe(recipe_id)

            if not recipe:
                self.view.show_error("Resep tidak ditemukan.")
                return

            RecipeDetailView(
                self.view.winfo_toplevel(),
                recipe=recipe,
                ingredients=ingredients,
                steps=steps
            )
        except Exception as e:
            self.view.show_error(f"Gagal membuka detail resep: {e}")

    def open_recipe_form(self, recipe_id=None):
        try:
            categories  = CategoryModel.get_all()
            recipe_data = RecipeModel.get_by_id(recipe_id) if recipe_id else None

            def on_save(data):
                self._save_recipe(data, recipe_id)

            RecipeFormView(
                self.view.winfo_toplevel(),
                categories=categories,
                on_save_callback=on_save,
                recipe_data=recipe_data
            )
        except Exception as e:
            self.view.show_error(f"Gagal membuka form: {e}")

    def _save_recipe(self, data, recipe_id=None):
        try:
            int_or_none = lambda v: int(v) if v else None
            if recipe_id:
                RecipeModel.update(
                    recipe_id,
                    data["category_id"], data["title"],
                    int_or_none(data["cooking_time"]),
                    int_or_none(data["portion"]),
                    int_or_none(data["calorie"]),
                    data["difficulty"]
                )
                IngredientModel.delete_by_recipe(recipe_id)
                StepModel.delete_by_recipe(recipe_id)
                rid = recipe_id
            else:
                rid = RecipeModel.create(
                    self.user["id"], data["category_id"], data["title"],
                    int_or_none(data["cooking_time"]),
                    int_or_none(data["portion"]),
                    int_or_none(data["calorie"]),
                    data["difficulty"]
                )

            for name, amount, unit in data["ingredients"]:
                IngredientModel.add(rid, name, amount, unit)
            for i, desc in enumerate(data["steps"], 1):
                StepModel.add(rid, i, desc)

            self.view.show_info("Resep berhasil disimpan!")
            self.load_recipes()
        except Exception as e:
            self.view.show_error(f"Gagal menyimpan resep: {e}")

    def delete_recipe(self, recipe_id):
        try:
            RecipeModel.delete(recipe_id)
            self.view.show_info("Resep berhasil dihapus.")
            self.load_recipes()
        except Exception as e:
            self.view.show_error(f"Gagal menghapus: {e}")

    # ── Favorites ────────────────────────────────────────────
    def show_favorites(self):
        try:
            favs = FavoriteModel.get_by_user(self.user["id"])
            self.view.load_recipes(favs)
            self.view.show_info(f"{len(favs)} resep favorit ditemukan.")
        except Exception as e:
            self.view.show_error(f"Gagal memuat favorit: {e}")

    def toggle_favorite(self, recipe_id):
        try:
            is_fav = FavoriteModel.is_favorite(self.user["id"], recipe_id)
            if is_fav:
                FavoriteModel.remove(self.user["id"], recipe_id)
                self.view.show_info("Resep dihapus dari favorit.")
            else:
                FavoriteModel.add(self.user["id"], recipe_id)
                self.view.show_info("Resep ditambahkan ke favorit! ⭐")
        except Exception as e:
            self.view.show_error(f"Gagal mengubah favorit: {e}")

    # ── Logout ───────────────────────────────────────────────
    def logout(self):
        self.app.on_logout()