import sqlite3
from typing import Generator
from app.core.config import DB_PATH

# Aquí va la dependencia de conexión (get_db).

def get_db() -> Generator[sqlite3.Connection, None, None]:
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    try:
        yield con
    finally:
        con.close()