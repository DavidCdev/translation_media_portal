import os
from sqlalchemy import (Column, Integer, String, Text, DateTime, JSON, create_engine, LargeBinary, func)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

DATABASE_URL = os.environ.get("DATABASE_URL")
Base = declarative_base()


class Translation(Base):
    __tablename__ = "translations"
    id = Column(Integer, primary_key=True)
    key = Column(String, index=True)
    locale = Column(String, index=True)
    content = Column(Text)
    metadata = Column(JSON)
    state = Column(String, default="Draft")
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class Media(Base):
    __tablename__ = "media"
    id = Column(Integer, primary_key=True)
    filename = Column(String)
    sha256 = Column(String, index=True)
    size = Column(Integer)
    uploaded_at = Column(DateTime, default=func.now())
    ref_count = Column(Integer, default=1)


class Site(Base):
    __tablename__ = "sites"
    url = Column(String, primary_key=True)
    metadata = Column(JSON)
    registered_at = Column(DateTime, default=func.now())


def get_engine(url: str | None = None):
    url = url or DATABASE_URL or "sqlite:///./dev.db"
    return create_engine(url, echo=False, future=True)


def init_db(url: str | None = None):
    engine = get_engine(url)
    Base.metadata.create_all(bind=engine)
    return sessionmaker(bind=engine)
