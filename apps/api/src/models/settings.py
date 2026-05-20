"""System settings model."""

from sqlalchemy import Column, String, JSON

from src.db.base import BaseModel


class Setting(BaseModel):
    """System settings model for configuration."""

    __tablename__ = "settings"

    key = Column(String(100), unique=True, nullable=False, index=True)
    value_json = Column(JSON, nullable=False)
    description = Column(String(500), nullable=True)

    def __repr__(self) -> str:
        return f"<Setting key={self.key}>"

