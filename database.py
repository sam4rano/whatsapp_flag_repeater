import sqlite3
import os
from datetime import datetime

DB_NAME = 'repeater.db'

def get_db_connection():
    """Creates and returns a connection to the SQLite database."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database with the required table."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS message_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            group_id TEXT NOT NULL,
            content_hash TEXT NOT NULL,
            occurrences INTEGER DEFAULT 1,
            last_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(group_id, content_hash)
        )
    ''')
    
    conn.commit()
    conn.close()

def log_message(group_id, content_hash):
    """
    Logs a message hash for a group. 
    Returns the new occurrence count if it exists, else returns 1 (new message).
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # Check if message exists
        cursor.execute('''
            SELECT occurrences FROM message_logs 
            WHERE group_id = ? AND content_hash = ?
        ''', (group_id, content_hash))
        
        row = cursor.fetchone()
        
        if row:
            # Increment occurrence
            new_count = row['occurrences'] + 1
            cursor.execute('''
                UPDATE message_logs 
                SET occurrences = ?, last_seen = ? 
                WHERE group_id = ? AND content_hash = ?
            ''', (new_count, datetime.now(), group_id, content_hash))
            conn.commit()
            return new_count
        else:
            # Insert new record
            cursor.execute('''
                INSERT INTO message_logs (group_id, content_hash, occurrences, last_seen)
                VALUES (?, ?, 1, ?)
            ''', (group_id, content_hash, datetime.now()))
            conn.commit()
            return 1
            
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return 0
    finally:
        conn.close()

