from models.base_model import BaseModel


class CategoryModel(BaseModel):

    @staticmethod
    def get_all():
        return CategoryModel.execute_query("SELECT * FROM categories", fetch=True)

    @staticmethod
    def add(name, description=""):
        return CategoryModel.execute_query(
            "INSERT INTO categories (name, description) VALUES (%s,%s)", (name, description)
        )

    @staticmethod
    def update(cat_id, name, description):
        CategoryModel.execute_query(
            "UPDATE categories SET name=%s, description=%s WHERE id=%s", (name, description, cat_id)
        )

    @staticmethod
    def delete(cat_id):
        CategoryModel.execute_query("DELETE FROM categories WHERE id=%s", (cat_id,))


class CommentModel(BaseModel):

    @staticmethod
    def add(user_id, recipe_id, content):
        return CommentModel.execute_query(
            "INSERT INTO comments (user_id, recipe_id, content) VALUES (%s,%s,%s)",
            (user_id, recipe_id, content)
        )

    @staticmethod
    def get_by_recipe(recipe_id):
        query = """
            SELECT c.*, u.username
            FROM comments c
            JOIN users u ON c.user_id = u.id
            WHERE c.recipe_id = %s
            ORDER BY c.created_at DESC
        """
        return CommentModel.execute_query(query, (recipe_id,), fetch=True)


class RatingModel(BaseModel):

    @staticmethod
    def add(user_id, recipe_id, rating):
        query = """
            INSERT INTO ratings (user_id, recipe_id, rating)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE rating = VALUES(rating)
        """
        return RatingModel.execute_query(query, (user_id, recipe_id, rating))

    @staticmethod
    def get_avg(recipe_id):
        query = "SELECT AVG(rating) AS avg_rating, COUNT(*) AS total FROM ratings WHERE recipe_id=%s"
        rows = RatingModel.execute_query(query, (recipe_id,), fetch=True)
        return rows[0] if rows else {"avg_rating": 0, "total": 0}


class FavoriteModel(BaseModel):

    @staticmethod
    def add(user_id, recipe_id):
        return FavoriteModel.execute_query(
            "INSERT IGNORE INTO favorites (user_id, recipe_id) VALUES (%s,%s)",
            (user_id, recipe_id)
        )

    @staticmethod
    def remove(user_id, recipe_id):
        FavoriteModel.execute_query(
            "DELETE FROM favorites WHERE user_id=%s AND recipe_id=%s", (user_id, recipe_id)
        )

    @staticmethod
    def get_by_user(user_id):
        query = """
            SELECT r.*, c.name AS category_name, u.username
            FROM favorites f
            JOIN recipes r    ON f.recipe_id   = r.id
            JOIN categories c ON r.category_id = c.id
            JOIN users u      ON r.user_id     = u.id
            WHERE f.user_id = %s
        """
        return FavoriteModel.execute_query(query, (user_id,), fetch=True)

    @staticmethod
    def is_favorite(user_id, recipe_id):
        rows = FavoriteModel.execute_query(
            "SELECT id FROM favorites WHERE user_id=%s AND recipe_id=%s",
            (user_id, recipe_id), fetch=True
        )
        return len(rows) > 0