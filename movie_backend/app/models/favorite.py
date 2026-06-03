from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Favorite(Base):
    __tablename__ = "favorites"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    movie_id = Column(
        String(100),
        nullable=False
    )

    movie_title = Column(
        String(255),
        nullable=False
    )

    poster = Column(
        String(500),
        nullable=True
    )

    user = relationship(
        "User",
        back_populates="favorites"
    )