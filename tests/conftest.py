from fastapi.testclient import TestClient
import pytest

from app.db.database import SessionLocal, init_db, seed_default_categories
from app.db.models import Base
from app.main import app


@pytest.fixture(scope="function")
def client():
    # Reset database tables for each test so tests stay independent.
    db = SessionLocal()
    Base.metadata.drop_all(bind=db.get_bind())
    Base.metadata.create_all(bind=db.get_bind())
    seed_default_categories(db)
    db.close()

    init_db()
    with TestClient(app) as test_client:
        yield test_client
