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
        compacted_messages TEXT,
        last_compacted_message_id INTEGER,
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

# return conversation details for given conversation_id
def get_conversation(conversation_id):
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM conversations WHERE id = ?", (conversation_id,))
    conversation = cursor.fetchone()
    connection.close()
    return dict(conversation) if conversation else None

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

# update conversation with compacted messages and last message id
def update_compacted_messages(conversation_id, compacted_messages, last_compacted_message_id):
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute("UPDATE conversations SET compacted_messages = ?, last_compacted_message_id = ? WHERE id = ?", (compacted_messages, last_compacted_message_id, conversation_id))
    connection.commit()
    connection.close()

# list messages after given message_id for given conversation_id
def list_messages_after(conversation_id, message_id):
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM messages WHERE conversation_id = ? AND id > ? ORDER BY timestamp ASC", (conversation_id, message_id))
    messages = cursor.fetchall()
    connection.close()
    return [dict(message) for message in messages]
    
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