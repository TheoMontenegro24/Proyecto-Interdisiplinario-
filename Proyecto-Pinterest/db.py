from contextlib import asynccontextmanager

from sqlmodel import SQLModel, Session, create_engine

DATABASE_URL = "sqlite:///database.db"

engine = create_engine(
    DATABASE_URL,
    echo=False,
    connect_args={
        "check_same_thread": False
    }
)


def get_session():

    with Session(engine) as session:

        yield session


@asynccontextmanager
async def create_all_table(app):

    SQLModel.metadata.create_all(engine)

    yield