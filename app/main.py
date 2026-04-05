from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import auth, categories, summary, transactions
from app.config import settings
from app.db.database import SessionLocal, init_db, seed_default_categories


@asynccontextmanager
async def lifespan(_: FastAPI):
	init_db()
	db = SessionLocal()
	try:
		seed_default_categories(db)
	finally:
		db.close()
	yield

app = FastAPI(title=settings.APP_NAME, version="1.0.0", lifespan=lifespan)


@app.get("/health")
def health_check() -> dict[str, str]:
	return {"status": "ok", "message": "API is running"}


app.include_router(auth.router)
app.include_router(categories.router)
app.include_router(transactions.router)
app.include_router(summary.router)
