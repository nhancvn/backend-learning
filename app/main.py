from fastapi import FastAPI
from app.routers import health
from app.routers import users

app = FastAPI()

app.include_router(health.router, prefix="/api")
app.include_router(users.router, prefix="/api")