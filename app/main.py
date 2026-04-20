from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from datetime import datetime, timezone
import os
import time


from app.database import engine, get_db, Base
from app import models, crud
from app.schemas import URLCreate, UrlResponse

app = FastAPI(title="URL Shortener", version="1.0.0")

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")

def create_tables():
    """Wait for DB and create tables — retries until PostgreSQL is ready."""
    max_retries = 10
    for attempt in range(max_retries):
        try:
            Base.metadata.create_all(bind=engine)
            print("✅ Database tables created successfully!")
            return
        except Exception as e:
            print(f"⏳ Waiting for database... attempt {attempt + 1}/{max_retries} ({e})")
            time.sleep(3)
    raise RuntimeError("❌ Could not connect to database after multiple retries")


@app.on_event("startup")
def startup_event():
    create_tables()

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/shorten", response_model=UrlResponse)
def shorten_url(payload: URLCreate, db: Session = Depends(get_db)):
    db_url = crud.create_short_url(
        db = db,
        long_url = str(payload.long_url),
        custom_code = payload.custom_code,
        expires_at = payload.expires_at
    )

    print("base short url====",BASE_URL, "---======", 
          db_url.short_code)
    return UrlResponse(
        short_url=f"{BASE_URL}/{db_url.short_code}",
        long_url=db_url.long_url,
        short_code = db_url.short_code,
        clicks = db_url.clicks,
        created_at = db_url.created_at
    )

@app.get("/{short_code}")
def redirect_url(short_code: str, db: Session = Depends(get_db)):
    db_url = crud.get_url_by_code(db=db, short_code=short_code)

    if not db_url:
        raise HTTPException(status_code=410,
                            details="Short URL not found")
    
    if db_url.expires_at and db_url.expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=410, details="This short URL has expired")
    crud.increment_clicks(db=db, url=db_url)
    return RedirectResponse(url=db_url.long_url, status_code=302)

@app.get("/stats/{short_code}", response_model=UrlResponse)
def get_stats(short_code: str, db: Session = Depends(get_db)):
    db_url = crud.get_url_by_code(db=db, short_code=short_code)
    if not db_url:
        raise HTTPException(status_code=404, details="Short URL not found")
    return UrlResponse(
        short_url=f"{BASE_URL}/{db_url.short_code}",
        long_url=db_url.long_url,
        short_code=db_url.short_code,
        clicks=db_url.clicks,
        created_at=db_url.created_at
    )
