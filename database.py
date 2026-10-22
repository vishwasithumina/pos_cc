from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

db_url = "postgresql+psycopg2://postgres:12345678@localhost:5432/practise"
engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, bind=engine, autoflush=False)

Base = declarative_base()