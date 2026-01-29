from sqlmodel import SQLModel, create_engine
from .config import DATABASE_URL
from ..models import Insight


# Engine creation
engine = create_engine(DATABASE_URL, echo=True)


def init_db():
    SQLModel.metadata.create_all(engine)
    print("Database connected and ready")