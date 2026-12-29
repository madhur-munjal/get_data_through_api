import os

from dotenv import load_dotenv
from sqlalchemy import create_engine

# from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, DeclarativeBase

load_dotenv()  # ✅ This loads .env variables into os.environ
# MYSQL_* names take priority; the older names are kept as a fallback.
mysql_username = os.getenv("MYSQL_USER") or os.getenv("mysql_username")
mysql_password = os.getenv("MYSQL_PASSWORD") or os.getenv("MYSQL_ROOT_PASSWORD")
hostname = os.getenv("MYSQL_HOST") or os.getenv("hostname")
database = os.getenv("MYSQL_DATABASE")
db_port = os.getenv("MYSQL_PORT") or os.getenv("db_port")
DATABASE_URL = f"mysql+mysqlconnector://{mysql_username}:{mysql_password}@{hostname}:{db_port}/{database}"
engine = create_engine(
    DATABASE_URL, pool_pre_ping=True, connect_args={"connect_timeout": 10}, echo=True
)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


# Base = declarative_base()
class Base(DeclarativeBase):
    def to_dict(self):
        return {
            column.name: getattr(self, column.name) for column in self.__table__.columns
        }


def get_db():
    """

    :return:
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
