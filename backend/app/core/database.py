from sqlalchemy import Engine
from .config import settings

# db_engine: Engine = Engine(str(settings.MYSQL_URI))
__db_engine: Engine|None = None

def get_db_engine() -> Engine:
    """
    Lazy loading function
    
    :return: Global Instance of Engine
    """
    global __db_engine
    if not __db_engine:
        __db_engine = Engine(str(settings.MYSQL_URI))
    return __db_engine