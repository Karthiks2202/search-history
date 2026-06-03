from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth import get_current_user

from app.models.favorite import Favorite
from app.schemas.favorite import FavoriteCreate

router = APIRouter(
    prefix="/favorites",
    tags=["Favorites"]
)


@router.post("/")
def add_favorite(
    favorite: FavoriteCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    new_favorite = Favorite(
        user_id=current_user.id,
        movie_id=favorite.movie_id,
        movie_title=favorite.movie_title,
        poster=favorite.poster
    )

    db.add(new_favorite)
    db.commit()

    return {
        "success": True,
        "message": "Movie added to favorites"
    }


@router.get("/")
def get_favorites(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    favorites = (
        db.query(Favorite)
        .filter(
            Favorite.user_id == current_user.id
        )
        .all()
    )

    return favorites