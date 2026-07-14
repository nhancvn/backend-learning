from fastapi import APIRouter
from app.schemas.user import User, UserCreate

router = APIRouter()

users = [
    User(id=1, name="Nha", email="nha@example.com"),
    User(id=2, name="Tanaka", email="tanaka@example.com")
]


@router.get("/users", response_model=list[User])
def get_users():
    return users

@router.post("/users")
def create_user(user: UserCreate):

    new_user = User(
        id=len(users) + 1,
        name=user.name,
        email=user.email
    )

    users.append(new_user)

    return {
        "message": "User created successfully",
        "user": new_user
    }