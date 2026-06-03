from fastapi import FastAPI

from app.database import Base, engine

from app.models.user import User
from app.models.favorite import Favorite
from app.models.search_history import SearchHistory

from app.routers import (
    auth,
    movies,
    favorites,
    history,
    dashboard
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Movie Backend API")

app.include_router(auth.router)
app.include_router(movies.router)
app.include_router(favorites.router)
app.include_router(history.router)
app.include_router(dashboard.router)