from sqlalchemy.orm import Session

from app.repositories.categories import CategoryRepository
from app.schemas.categories import CategoriesSchema, CategoriesCreateSchema, CategoriesUpdateSchema
from app.core.config import settings
from app.cache.redis import RedisCacheBackend


class CategoryNotFound(Exception):
    """Category not found exception."""


class CategoriesService:
    def __init__(self, 
    db = Session,
    ) -> None:
        self.db = db
        self.cache = RedisCacheBackend(settings.redis_url, settings.cache_ttl_seconds)
        self.cache_categories_key = settings.cache_categories_key
        self.categories_repository = CategoryRepository(db)


    def list_categories(self) -> list[CategoriesSchema]:
        cache_categories = self.cache.get(settings.cache_categories_key)
        if cache_categories:
            return cache_categories
        
        categories_orm = self.categories_repository.get_all()

        categories_orm_to_schema = [CategoriesSchema.model_validate(category) for category in categories_orm]
        categories_schema_to_json = [CategoriesSchema.model_dump(category) for category in categories_orm_to_schema]
        self.cache.set(settings.cache_categories_key, categories_schema_to_json)
        return categories_orm_to_schema


    def create_category(self, category_create: CategoriesCreateSchema) -> CategoriesSchema: 
        self.cache.delete(settings.cache_categories_key)

        category_orm = self.categories_repository.create(name=category_create.name)
        self.db.commit()
        return CategoriesSchema.model_validate(category_orm)


    def update_category(self, category_id: str, category_update: CategoriesUpdateSchema) -> CategoriesSchema:
        self.cache.delete(settings.cache_categories_key)

        category_for_update = self.categories_repository.get_category_by_id(category_id=category_id)
        if not category_for_update:
            raise Exception(f"Category with id {category_id} not found")
        category_for_update.name = category_update.name
        self.db.commit()
        return CategoriesSchema.model_validate(category_for_update)


    def delete_category(self, category_id: str) -> None:
        self.cache.delete(settings.cache_categories_key)
        
        category_for_delete = self.categories_repository.get_category_by_id(category_id=category_id)
        if not category_for_delete:
            raise Exception(f"Category with id {category_id} not found")
        self.categories_repository.delete(category_for_delete)
        self.db.commit()