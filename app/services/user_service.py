from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.security import create_access_token, verify_password

from app.core.security import hash_password
from app.models import User
from app.schemas.user import UserCreate, UserUpdate


def get_user_by_username(db: Session, username: str) -> User | None:
    # Tìm user theo username, trả về None nếu không có
    stmt = select(User).where(User.username == username)
    return db.scalars(stmt).first()


def get_user(db: Session, user_id: int) -> User:
    # Tìm user theo id, không có thì báo lỗi 404
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


def list_users(db: Session) -> list[User]:
    # Lấy toàn bộ danh sách user, sắp theo id
    stmt = select(User).order_by(User.id)
    return list(db.scalars(stmt))


def create_user(db: Session, payload: UserCreate) -> User:
    # Username trùng thì báo lỗi 409
    if get_user_by_username(db, payload.username) is not None:
        raise HTTPException(status_code=409, detail="Username already exists")

    user = User(
        username=payload.username,
        hashed_password=hash_password(payload.password),
        role=payload.role,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_user(db: Session, user_id: int, payload: UserUpdate) -> User:
    user = get_user(db, user_id)

    # Username mới trùng với user KHÁC (không phải chính nó) thì báo lỗi 409
    existing = get_user_by_username(db, payload.username)
    if existing is not None and existing.id != user_id:
        raise HTTPException(status_code=409, detail="Username already exists")

    user.username = payload.username
    user.role = payload.role
    if payload.password is not None:
        user.hashed_password = hash_password(payload.password)

    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int) -> None:
    user = get_user(db, user_id)
    db.delete(user)
    db.commit()

def login(db: Session, username: str, password: str) -> str:
    user = get_user_by_username(db, username)
    if user is None or not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    return create_access_token(user.username)