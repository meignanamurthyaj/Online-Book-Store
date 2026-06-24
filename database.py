from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import mysql.connector

# URL (Update password if needed)
URL = "mysql+pymysql://root:Meignanam%401992@localhost/book_store_db"

# CREATE ENGINE
engine = create_engine(URL)

# CREATE SESSION
SessionLocal = sessionmaker(
    autocommit = False,
    autoflush = False,
    bind = engine
)

# BASE CLASS
Base = declarative_base()

# --- ADD THIS FUNCTION TO FIX THE IMPORT ERROR ---
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Meignanam@1992",
        database="book_store_db"
    )