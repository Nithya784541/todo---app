import sqlite3
def get_connection():
    conn=sqlite3.connect('todo.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn=get_connection()
    conn.execute("""
CREATE TABLE IF NOT EXISTS lists (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP

    )
    """    ) 

    conn.commit()
    conn.close()
