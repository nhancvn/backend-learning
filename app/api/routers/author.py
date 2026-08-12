from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.author import AuthorCreate, AuthorUpdate, AuthorResponse
from app.services import author as author_service


router = APIRouter(
    prefix="/authors",
    tags=["Authors"]
)


@router.get("/", response_model=list[AuthorResponse])
def get_authors(db: Session = Depends(get_db)):
    return author_service.get_authors(db)


@router.get("/{author_id}", response_model=AuthorResponse)
def get_author(author_id: int, db: Session = Depends(get_db)):
    author = author_service.get_author(db, author_id)

    if author is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Author not found"
        )

    return author


@router.post(
    "/",
    response_model=AuthorResponse,
    status_code=status.HTTP_201_CREATED
)
def create_author(
    author: AuthorCreate,
    db: Session = Depends(get_db)
):
    return author_service.create_author(db, author)


@router.put("/{author_id}", response_model=AuthorResponse)
def update_author(
    author_id: int,
    author: AuthorUpdate,
    db: Session = Depends(get_db)
):
    updated_author = author_service.update_author(
        db,
        author_id,
        author
    )

    if updated_author is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Author not found"
        )

    return updated_author


@router.delete("/{author_id}")
def delete_author(
    author_id: int,
    db: Session = Depends(get_db)
):
    deleted_author = author_service.delete_author(
        db,
        author_id
    )

    if deleted_author is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Author not found"
        )

    return {
        "message": "Author deleted successfully"
    }