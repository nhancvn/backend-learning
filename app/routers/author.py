from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.author import Author
from app.schemas.author import AuthorCreate, AuthorResponse

router = APIRouter()


@router.get("/authors", response_model=list[AuthorResponse])
def read_authors(db: Session = Depends(get_db)):
    return db.query(Author).all()


@router.post("/authors", response_model=AuthorResponse)
def create_author(author: AuthorCreate, db: Session = Depends(get_db)):
    new_author = Author(name=author.name)

    db.add(new_author)
    db.commit()
    db.refresh(new_author)

    return new_author


@router.get("/authors/{author_id}", response_model=AuthorResponse)
def read_author(author_id: int, db: Session = Depends(get_db)):
    author = db.query(Author).filter(Author.id == author_id).first()

    if author is None:
        return {"message": "Author not found"}

    return author