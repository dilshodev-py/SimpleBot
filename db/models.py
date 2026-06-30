from typing import List
from typing import Optional
from sqlalchemy import ForeignKey, create_engine, BIGINT
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

engine = create_engine("postgresql+psycopg2://postgres:1@db:5432/postgres")
Session = sessionmaker(engine)


class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "user_account"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id : Mapped[int] = mapped_column(BIGINT)
    fullname: Mapped[Optional[str]]



