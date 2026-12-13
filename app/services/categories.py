from sqlalchemy.orm import Session

from app.repositories.categories import CategoryRepository
from app.schemas.categories import CategoriesSchema, CategoriesCreateSchema, CategoriesUpdateSchema


class CategoryNotFound(Exception):
    """Category not found exception."""


class CategoriesService:
    def __init__(self, db = Session) -> None:
        self.db = db
        self.categories_repository = CategoryRepository(db)


    def list_categories(self) -> list[CategoriesSchema]:
        categories_orm = self.categories_repository.get_all()
        return [CategoriesSchema.model_validate(category) for category in categories_orm]


    def create_category(self, category_create: CategoriesCreateSchema) -> CategoriesSchema: 
        category_orm = self.categories_repository.create(name=category_create.name)
        self.db.commit()
        return CategoriesSchema.model_validate(category_orm)


    def update_category(self, category_id: str, category_update: CategoriesUpdateSchema) -> CategoriesSchema:
        category_for_update = self.categories_repository.get_category_by_id(category_id=category_id)
        if not category_for_update:
            raise Exception(f"Category with id {category_id} not found")
        category_for_update.name = category_update.name
        self.db.commit()
        return CategoriesSchema.model_validate(category_for_update)


    def delete_category(self, category_id: str) -> None:
        category_for_delete = self.categories_repository.get_category_by_id(category_id=category_id)
        if not category_for_delete:
            raise Exception(f"Category with id {category_id} not found")
        self.categories_repository.delete(category_for_delete)
        self.db.commit()