from fastapi import FastAPI

from app.api.routers import author, books, categories
from app.admin import setup_admin
from app.db.session import engine


app = FastAPI(title="FastAPI Week 2")


@app.get("/")
def root():
    return {
        "message": "Hello World"
    }


app.include_router(author.router)
app.include_router(books.router)
app.include_router(categories.router)

setup_admin(app, engine)