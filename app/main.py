from fastapi import FastAPI

from app.database import Base, engine
from app.models.music import Music

from app.routers import health
from app.routers import music

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Music API")
@app.get("/")
def hello():
    return {
        "message": "Hello World"
    }

app.include_router(health.router)
app.include_router(music.router)