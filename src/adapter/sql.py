from sqlmodel import create_engine,Session

from src.core.settings import SETTINGS
from contextlib import contextmanager
from loguru import logger

engine = create_engine(
    url=SETTINGS.sql_db_url,
    echo=False,
)

@contextmanager
def get_db_session():
    try:
        with Session(engine) as session:
            try:
                logger.trace("db session begin")
                yield session

                logger.trace("db session end")

                session.commit()
                logger.trace("db session commit")

            except Exception as e:
                logger.exception(e)
                session.rollback()
                raise
            finally:
                logger.trace("db session close")
    except Exception as e:
        logger.error("无法创建session")
        logger.exception(e)