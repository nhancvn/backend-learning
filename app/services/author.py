from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.author import Author
from app.models.book import Book
from app.schemas.author import AuthorCreate, AuthorUpdate


def get_authors(db: Session):
    return db.query(Author).all()


def get_author(db: Session, author_id: int):
    return db.query(Author).filter(Author.id == author_id).first()


def create_author(db: Session, author: AuthorCreate):
    new_author = Author(name=author.name)

    db.add(new_author)
    db.commit()
    db.refresh(new_author)

    return new_author


def update_author(
    db: Session,
    author_id: int,
    author: AuthorUpdate,
):
    db_author = get_author(db, author_id)

    if db_author is None:
        return None

    db_author.name = author.name

    db.commit()
    db.refresh(db_author)

    return db_author


def delete_author(db: Session, author_id: int):
    db_author = get_author(db, author_id)

    if db_author is None:
        return None

    book_count = (
        db.query(Book)
        .filter(Book.author_id == author_id)
        .count()
    )

    if book_count > 0:
        raise HTTPException(
            status_code=409,
            detail="Cannot delete author while books exist",
        )

    db.delete(db_author)
    db.commit()

    return db_author