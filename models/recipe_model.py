from models.base_model import BaseModel


class RecipeModel(BaseModel):

    # ---------- CREATE ----------
    @staticmethod
    def create(user_id, category_id, title, cooking_time, portion, calorie, difficulty):
        query = """
            INSERT INTO recipes (user_id, category_id, title, cooking_time, `portion`, calorie, difficulty)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        return RecipeModel.execute_query(
            query, (user_id, category_id, title, cooking_time, portion, calorie, difficulty)
        )

    # ---------- READ ----------
    @staticmethod
    def get_all():
        query = """
            SELECT r.*, u.username, c.name AS category_name
            FROM recipes r
            JOIN users u      ON r.user_id     = u.id
            JOIN categories c ON r.category_id = c.id
            ORDER BY r.created_at DESC
        """
        return RecipeModel.execute_query(query, fetch=True)

    @staticmethod
    def get_by_id(recipe_id):
        query = """
            SELECT r.*, u.username, c.name AS category_name
            FROM recipes r
            JOIN users u      ON r.user_id     = u.id
            JOIN categories c ON r.category_id = c.id
            WHERE r.id = %s
        """
        rows = RecipeModel.execute_query(query, (recipe_id,), fetch=True)
        return rows[0] if rows else None

    @staticmethod
    def get_by_user(user_id):
        query = """
            SELECT r.*, c.name AS category_name
            FROM recipes r
            JOIN categories c ON r.category_id = c.id
            WHERE r.user_id = %s
            ORDER BY r.created_at DESC
        """
        return RecipeModel.execute_query(query, (user_id,), fetch=True)

    @staticmethod
    def search(keyword):
        query = """
            SELECT r.*, u.username, c.name AS category_name
            FROM recipes r
            JOIN users u      ON r.user_id     = u.id
            JOIN categories c ON r.category_id = c.id
            WHERE r.title LIKE %s
            ORDER BY r.created_at DESC
        """
        return RecipeModel.execute_query(query, (f"%{keyword}%",), fetch=True)

    # ---------- UPDATE ----------
    @staticmethod
    def update(recipe_id, category_id, title, cooking_time, portion, calorie, difficulty):
        query = """
            UPDATE recipes
            SET category_id=%s, title=%s, cooking_time=%s,
                `portion`=%s, calorie=%s, difficulty=%s
            WHERE id=%s
        """
        RecipeModel.execute_query(
            query, (category_id, title, cooking_time, portion, calorie, difficulty, recipe_id)
        )

    # ---------- DELETE ----------
    @staticmethod
    def delete(recipe_id):
        RecipeModel.execute_query("DELETE FROM recipes WHERE id=%s", (recipe_id,))


class IngredientModel(BaseModel):

    @staticmethod
    def add(recipe_id, name, amount, unit):
        query = "INSERT INTO ingredients (recipe_id, name, amount, unit) VALUES (%s,%s,%s,%s)"
        return IngredientModel.execute_query(query, (recipe_id, name, amount, unit))

    @staticmethod
    def get_by_recipe(recipe_id):
        return IngredientModel.execute_query(
            "SELECT * FROM ingredients WHERE recipe_id=%s", (recipe_id,), fetch=True
        )

    @staticmethod
    def delete_by_recipe(recipe_id):
        IngredientModel.execute_query("DELETE FROM ingredients WHERE recipe_id=%s", (recipe_id,))


class StepModel(BaseModel):

    @staticmethod
    def add(recipe_id, step_number, description):
        query = "INSERT INTO steps (recipe_id, step_number, description) VALUES (%s,%s,%s)"
        return StepModel.execute_query(query, (recipe_id, step_number, description))

    @staticmethod
    def get_by_recipe(recipe_id):
        return StepModel.execute_query(
            "SELECT * FROM steps WHERE recipe_id=%s ORDER BY step_number", (recipe_id,), fetch=True
        )

    @staticmethod
    def delete_by_recipe(recipe_id):
        StepModel.execute_query("DELETE FROM steps WHERE recipe_id=%s", (recipe_id,))
