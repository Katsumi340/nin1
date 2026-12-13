from fastapi.params import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.services.task import TaskService
from app.services.categories import CategoriesService


def get_task_service(db: Session = Depends(get_db)) -> TaskService:
    return TaskService(db)


def get_categories_service(db: Session = Depends(get_db)) -> CategoriesService:
    return CategoriesService(db)