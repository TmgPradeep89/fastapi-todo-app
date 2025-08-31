from fastapi import FastAPI
from app.core.config import settings

from app.api.routes import auth, todo

app = FastAPI(title=settings.APP_NAME)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(todo.router, prefix="/todos", tags=["todos"])
