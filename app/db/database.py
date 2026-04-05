from sqlalchemy import create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

from app.config import settings


sqlite_connect_args = {}
if settings.DATABASE_URL.startswith("sqlite"):
	sqlite_connect_args = {"check_same_thread": False}

engine = create_engine(settings.DATABASE_URL, connect_args=sqlite_connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def init_db() -> None:
	from app.db import models  # noqa: F401

	Base.metadata.create_all(bind=engine)


def seed_default_categories(db: Session) -> None:
	from app.db.models import Category

	default_categories = ["Food", "Rent", "Salary", "Transport", "Utilities"]
	for name in default_categories:
		exists = db.query(Category).filter(Category.name == name, Category.user_id.is_(None)).first()
		if not exists:
			db.add(Category(name=name, user_id=None))
	db.commit()
