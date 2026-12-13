from pydantic import BaseModel


class CategoriesSchema(BaseModel):
    model_config = {
        "from_attributes": True,}

    id: str
    name: str
    

class CategoriesCreateSchema(BaseModel):
    name: str


class CategoriesUpdateSchema(BaseModel):
    name: str | None = None
    