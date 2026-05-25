from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# PostgreSQL Connection URL
DATABASE_URL = "postgresql://postgres:Indu%401234@localhost/relationship_db"

# Create Engine
engine = create_engine(DATABASE_URL)

# Session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base Class
Base = declarative_base()

# Dependency
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()