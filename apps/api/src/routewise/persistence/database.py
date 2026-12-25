from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

class Database:
    def __init__(self, url: str) -> None:
        connection_options = {}

        if make_url(url).get_backend_name() == "sqlite":
            connection_options = {"check_same_thread": False}

        self.engine = create_engine(
            url,
            connect_args=connection_options,
            pool_pre_ping=True,
            hide_parameters=True,
        )

        self.sessions = sessionmaker(
            bind=self.engine,
            expire_on_commit=False,
        )

    def close(self) -> None:
        self.engine.dispose()