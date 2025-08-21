#!/usr/bin/env python3
"""
Test script to verify database functionality.
"""

import sqlite3
import uuid
from datetime import datetime
from config import Config

def test_db_operations():
    """Test database operations."""
    # Initialize database
    conn = sqlite3.connect(Config.DATABASE_PATH)
    c = conn.cursor()
    
    # Create tables if they don't exist
    c.execute('''CREATE TABLE IF NOT EXISTS threads
                 (id TEXT PRIMARY KEY, title TEXT, created_at TIMESTAMP)''')
    c.execute('''CREATE TABLE IF NOT EXISTS messages
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  thread_id TEXT,
                  role TEXT,
                  content TEXT,
                  timestamp TIMESTAMP,
                  FOREIGN KEY (thread_id) REFERENCES threads (id))''')
    
    # Test creating a thread
    thread_id = str(uuid.uuid4())
    title = "Test Thread"
    created_at = datetime.now()
    
    c.execute("INSERT INTO threads (id, title, created_at) VALUES (?, ?, ?)",
              (thread_id, title, created_at))
    
    # Test adding messages
    c.execute("INSERT INTO messages (thread_id, role, content, timestamp) VALUES (?, ?, ?, ?)",
              (thread_id, "user", "Hello, world!", datetime.now()))
    c.execute("INSERT INTO messages (thread_id, role, content, timestamp) VALUES (?, ?, ?, ?)",
              (thread_id, "assistant", "Hi there! How can I help you today?", datetime.now()))
    
    # Commit changes
    conn.commit()
    
    # Test retrieving data
    c.execute("SELECT id, title, created_at FROM threads WHERE id = ?", (thread_id,))
    thread = c.fetchone()
    print(f"Thread: {thread}")
    
    c.execute("SELECT role, content, timestamp FROM messages WHERE thread_id = ? ORDER BY timestamp", 
              (thread_id,))
    messages = c.fetchall()
    print(f"Messages: {messages}")
    
    # Clean up test data
    c.execute("DELETE FROM messages WHERE thread_id = ?", (thread_id,))
    c.execute("DELETE FROM threads WHERE id = ?", (thread_id,))
    conn.commit()
    
    # Close connection
    conn.close()
    
    print("Database operations test completed successfully!")

if __name__ == "__main__":
    test_db_operations()