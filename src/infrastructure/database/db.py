from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from functools import lru_cache
from typing import Generator
from config.config import get_db_url

@lru_cache
def get_engine():
    return create_engine(get_db_url(), pool_pre_ping=True, future=True)

@lru_cache
def get_sessionmaker() -> sessionmaker:
    return sessionmaker(bind=get_engine(), autoflush=False, autocommit=False, future=True)

# Dependencia para FastAPI
def get_db() -> Generator[Session, None, None]:
    SessionLocal = get_sessionmaker()
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



if __name__ == "__main__":
    from sqlalchemy import text
    print("Probando conexión...")
    print("Cadena de conexión:", get_db_url())

    try:
        # get_db() es un generator, así que lo usamos con next()
        db = next(get_db())
        result = db.execute(text("SELECT version();"))
        print("Versión de PostgreSQL:", result.scalar())
    except Exception as e:
        print("Error al conectar:", e)
    finally:
        db.close()