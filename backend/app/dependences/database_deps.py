from typing import Annotated, Generator
from fastapi import Depends

from sqlalchemy import Engine
from sqlalchemy.orm import Session, sessionmaker, scoped_session

from app.core import get_db_engine

def get_db_session()-> Generator[Session, None, None]:
    with Session(get_db_engine()) as session:
        yield session

DBSessionDeps = Annotated[Session, Depends(get_db_session)]