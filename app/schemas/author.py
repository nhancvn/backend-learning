from pydantic import BaseModel, Field

class AuthorCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)

class AuthorUpdate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)

class AuthorResponse(BaseModel):
    id: int
    name: str

    model_config = {
        "from_attributes": True
    }