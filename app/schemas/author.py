from pydantic import BaseModel


class AuthorCreate(BaseModel):
    name: str


class AuthorResponse(BaseModel):
    id: int
    name: str

    model_config = {
        "from_attributes": True
    }