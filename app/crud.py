from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import URL
from app.encoder import encode
from datetime import datetime

def create_short_url(db : Session, long_url: str, custom_code: str = None, expires_at : datetime = None):

    db_url = URL(long_url=long_url, custom_code=custom_code, expires_at=expires_at)
    db.add(db_url)
    db.flush()

    print("db_url--",db_url)
    short_code = custom_code if custom_code else encode(db_url.id)
    print("short_code---",short_code)
    db_url.short_code = short_code

    db.commit()
    db.refresh(db_url)
    return db_url

def get_url_by_code(db : Session, short_code: str):
    if db.query(URL).filter(URL.short_code == short_code).first():
        return db.query(URL).filter(URL.short_code == short_code).first()
    else:
        print("not Found============")

def increment_clicks(db: Session, url: URL):
    url.clicks += 1
    db.commit()

