from sqlalchemy.orm import Session

from app.core.config import settings
from app.repositories.task import TaskRepository
from app.cache.redis import RedisCacheBackend
from app.schemas.task import TaskSchema, TaskCreateSchema, TaskUpdateSchema


class TaskNotFound(Exception):
    """Task not found exception."""


class TaskService:
    def __init__(self, 
        db: Session, 
    ) -> None:
        self.db = db
        self.cache = RedisCacheBackend(settings.redis_url, settings.cache_ttl_seconds)
        self.cache_task_key = settings.cache_task_key
        self.task_repository = TaskRepository(db)


    def list_tasks(self) -> list[TaskSchema]:
        cached_task = self.cache.get(settings.cache_task_key)
        if cached_task:
            return cached_task
        
        tasks_orm = self.task_repository.get_all()
        tasks_orm_schema = [TaskSchema.model_validate(task) for task in tasks_orm]
        tasks_for_cache = [TaskSchema.model_dump(task) for task in tasks_orm_schema]
        self.cache.set(self.cache_task_key, tasks_for_cache)
        return tasks_orm_schema


    def create_task(self, task_create: TaskCreateSchema) -> TaskSchema:
        self.cache.delete(settings.cache_task_key)

        task_orm = self.task_repository.create(title=task_create.title)
        self.db.commit()
        return TaskSchema.model_validate(task_orm)


    def update_task(self, task_id: str, task_update: TaskUpdateSchema) -> TaskSchema:
        self.cache.delete(settings.cache_task_key)

        task_for_update = self.task_repository.get_by_id(task_id=task_id)
        if not task_for_update:
            raise TaskNotFound(f"Task with id {task_id} not found")
        if task_update.title:
            task_for_update.title = task_update.title
        if task_update.completed is not None:
            task_for_update.completed = task_update.completed
        self.db.commit()
        return TaskSchema.model_validate(task_for_update)


    def delete_task(self, task_id: str) -> None:
        self.cache.delete(settings.cache_task_key)

        task_for_delete = self.task_repository.get_by_id(task_id=task_id)
        if not task_for_delete:
            raise TaskNotFound(f"Task with id {task_id} not found")
        self.task_repository.delete(task_for_delete)
        self.db.commit()