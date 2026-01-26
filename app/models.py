from pydantic import BaseModel
from typing import Optional, Dict
from datetime import datetime


class TranslationBase(BaseModel):
    key: str
    locale: str
    content: str
    metadata: Optional[Dict] = {}


class TranslationCreate(TranslationBase):
    pass


class TranslationOut(TranslationBase):
    id: int
    state: str
    created_at: datetime
    updated_at: datetime


class TranslationEdit(BaseModel):
    content: str
    metadata: Optional[Dict] = {}


class StateUpdate(BaseModel):
    state: str


class MediaOut(BaseModel):
    id: int
    filename: str
    sha256: str
    size: int
    duplicate: bool


class MediaUploadResponse(BaseModel):
    media_id: int
    duplicate: bool


