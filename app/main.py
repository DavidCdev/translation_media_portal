from fastapi import FastAPI
from app.db.simulated import SimulatedDB
from app.api.translations import router as translations_router
from app.api.media import router as media_router
from app.api.analytics import router as analytics_router
from app.api.sites import router as sites_router
from app.db.sql import DATABASE_URL, init_db
import os

app = FastAPI(title="Translation & Media Portal")


@app.on_event("startup")
async def startup():
    # If DATABASE_URL provided and not using the in-memory simulated DB, prepare SQL DB
    db_url = os.environ.get("DATABASE_URL")
    if db_url and db_url.startswith("postgres"):
        # initialize SQL DB (simple create_all for dev)
        SessionLocal = init_db(db_url)
        app.state.sql_session = SessionLocal
        app.state.db = SimulatedDB()  # keep simulated wrapper for now — swapping is future work
    else:
        app.state.db = SimulatedDB()


@app.get("/", tags=["root"])
async def root():
    return {"message": "Translation & Media Portal is running"}


app.include_router(translations_router, prefix="/translations", tags=["translations"])
app.include_router(media_router, prefix="/media", tags=["media"])
app.include_router(analytics_router, prefix="/analytics", tags=["analytics"])
app.include_router(sites_router, prefix="/sites", tags=["sites"])
