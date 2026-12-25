import sqlite3

DATABASE = "rr_agent.db"


def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_tables():
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS conversations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        conversation_id INTEGER NOT NULL,
        message TEXT NOT NULL,
        role TEXT NOT NULL,
        tokens INTEGER,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)
    connection.commit()
    connection.close()

# create conversation and return its id
def create_conversation(title):
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO conversations (title) VALUES (?)", (title,))
    connection.commit()
    conversation_id = cursor.lastrowid
    connection.close() 
    return conversation_id

def insert_message(conversation_id, message, role, tokens):
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO messages (conversation_id, message, role, tokens) VALUES (?, ?, ?, ?)", (conversation_id, message, role, tokens))
    connection.commit()
    connection.close()
    
# list all messages under a given conversation_id
# return it as list of dictionaries
def list_messages(conversation_id):
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM messages WHERE conversation_id = ? ORDER BY timestamp ASC", (conversation_id,))
    messages = cursor.fetchall()
    connection.close()
    return [dict(message) for message in messages]

def list_conversations():
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM conversations ORDER BY timestamp ASC")
    conversations = cursor.fetchall()
    connection.close()
    return conversations