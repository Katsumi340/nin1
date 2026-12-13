from fastapi import APIRouter, Depends, HTTPException, status

from app.api.dependencies import get_categories_service
from app.schemas.categories import CategoriesSchema, CategoriesCreateSchema, CategoriesUpdateSchema
from app.services.categories import CategoriesService, CategoryNotFound


router = APIRouter(
    prefix="/categories"
)

@router.get("")
def get_all_categories(category_service: CategoriesService = Depends(get_categories_service)) -> list[CategoriesSchema]:
    return category_service.list_categories()


@router.post("", status_code=status.HTTP_201_CREATED)
def create_category(
    payload: CategoriesCreateSchema,
    category_service: CategoriesService = Depends(get_categories_service)
) -> CategoriesSchema:
    return category_service.create_category(category_create=payload)


@router.patch("/{category_id}")
def update_category(
    category_id: str,
    payload: CategoriesUpdateSchema, 
    category_service: CategoriesService = Depends(get_categories_service)
) -> CategoriesSchema:
    try:
        return category_service.update_category(category_id=category_id, category_update=payload)
    except CategoryNotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(
    category_id: str,
    category_service: CategoriesService = Depends(get_categories_service)
) -> None:
    try:
        return category_service.delete_category(category_id=category_id)
    except CategoryNotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)