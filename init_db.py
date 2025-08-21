#!/usr/bin/env python3
"""
Database initialization script.
This script can be used to initialize the database schema.
"""

import sqlite3
from config import Config
from datetime import datetime

def init_db():
    """Initialize the database schema."""
    conn = sqlite3.connect(Config.DATABASE_PATH)
    c = conn.cursor()
    
    # Create threads table
    c.execute('''CREATE TABLE IF NOT EXISTS threads
                 (id TEXT PRIMARY KEY, title TEXT, created_at TIMESTAMP)''')
    
    # Create messages table
    c.execute('''CREATE TABLE IF NOT EXISTS messages
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  thread_id TEXT,
                  role TEXT,
                  content TEXT,
                  timestamp TIMESTAMP,
                  FOREIGN KEY (thread_id) REFERENCES threads (id))''')
    
    conn.commit()
    conn.close()
    print(f"Database initialized successfully at {Config.DATABASE_PATH}")

def test_connection():
    """Test database connection."""
    try:
        conn = sqlite3.connect(Config.DATABASE_PATH)
        c = conn.cursor()
        c.execute("SELECT sqlite_version()")
        version = c.fetchone()
        conn.close()
        print(f"SQLite version: {version[0]}")
        return True
    except Exception as e:
        print(f"Database connection failed: {e}")
        return False

if __name__ == "__main__":
    print("Initializing chatbot database...")
    if test_connection():
        init_db()
        print("Setup complete!")
    else:
        print("Setup failed!")