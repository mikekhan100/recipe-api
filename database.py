import sqlite3
from contextlib import closing

DATABASE = 'recipes.db'

def init_db():
    """Initialize the database with schema"""
    with closing(sqlite3.connect(DATABASE)) as conn:
        with closing(conn.cursor()) as cursor:
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS recipes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    ingredients TEXT NOT NULL,
                    instructions TEXT,
                    prep_time INTEGER,
                    cook_time INTEGER
                )
            ''')
            conn.commit()

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Makes rows dict-like
    return conn