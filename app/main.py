from fastapi import FastAPI

from app.api.routers import author, books

app = FastAPI(title="FastAPI Week 2")


@app.get("/")
def root():
    return {
        "message": "Hello World"
    }


app.include_router(author.router)
app.include_router(books.router)