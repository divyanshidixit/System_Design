from pydantic import BaseModel, HttpUrl
from datetime import datetime
from typing import Optional


class URLCreate(BaseModel):
    long_url : HttpUrl
    custom_code : Optional[str] = None
    expires_at : Optional[datetime] = None

class UrlResponse(BaseModel):
    short_url : str
    long_url : str
    short_code : str
    clicks : int
    created_at : datetime

    class Config:
        from_attributes = True

