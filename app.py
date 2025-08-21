import streamlit as st
import sqlite3
import uuid
from datetime import datetime
from langchain_core.messages import HumanMessage
from graph import graph
from config import Config

# Initialize database
def init_db():
    conn = sqlite3.connect(Config.DATABASE_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS threads
                 (id TEXT PRIMARY KEY, title TEXT, created_at TIMESTAMP)''')
    c.execute('''CREATE TABLE IF NOT EXISTS messages
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  thread_id TEXT,
                  role TEXT,
                  content TEXT,
                  timestamp TIMESTAMP,
                  FOREIGN KEY (thread_id) REFERENCES threads (id))''')
    conn.commit()
    conn.close()

# Database operations
def create_thread(title):
    thread_id = str(uuid.uuid4())
    conn = sqlite3.connect(Config.DATABASE_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO threads (id, title, created_at) VALUES (?, ?, ?)",
              (thread_id, title, datetime.now()))
    conn.commit()
    conn.close()
    return thread_id

def get_threads():
    conn = sqlite3.connect(Config.DATABASE_PATH)
    c = conn.cursor()
    c.execute("SELECT id, title, created_at FROM threads ORDER BY created_at DESC")
    threads = c.fetchall()
    conn.close()
    return threads

def delete_thread(thread_id):
    conn = sqlite3.connect(Config.DATABASE_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM messages WHERE thread_id = ?", (thread_id,))
    c.execute("DELETE FROM threads WHERE id = ?", (thread_id,))
    conn.commit()
    conn.close()

def save_message(thread_id, role, content):
    conn = sqlite3.connect(Config.DATABASE_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO messages (thread_id, role, content, timestamp) VALUES (?, ?, ?, ?)",
              (thread_id, role, content, datetime.now()))
    conn.commit()
    conn.close()

def get_messages(thread_id):
    conn = sqlite3.connect(Config.DATABASE_PATH)
    c = conn.cursor()
    c.execute("SELECT role, content, timestamp FROM messages WHERE thread_id = ? ORDER BY timestamp", 
              (thread_id,))
    messages = c.fetchall()
    conn.close()
    return messages

# Initialize session state
if 'thread_id' not in st.session_state:
    st.session_state.thread_id = None
if 'messages' not in st.session_state:
    st.session_state.messages = []

# Initialize database
init_db()

# Sidebar for thread management
with st.sidebar:
    st.title("Chat Threads")
    
    # New chat button
    if st.button("New Chat"):
        st.session_state.thread_id = None
        st.session_state.messages = []
        st.rerun()
    
    # Display existing threads
    threads = get_threads()
    for thread_id, title, created_at in threads:
        col1, col2 = st.columns([3, 1])
        with col1:
            if st.button(title, key=f"thread_{thread_id}"):
                st.session_state.thread_id = thread_id
                st.session_state.messages = get_messages(thread_id)
                st.rerun()
        with col2:
            if st.button("🗑️", key=f"delete_{thread_id}"):
                delete_thread(thread_id)
                if st.session_state.thread_id == thread_id:
                    st.session_state.thread_id = None
                    st.session_state.messages = []
                st.rerun()

# Main chat interface
st.title("LangGraph Chatbot")

# If no thread is selected, create a new one
if st.session_state.thread_id is None:
    st.session_state.thread_id = create_thread(f"Chat {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    st.session_state.messages = []

# Display chat messages
for role, content, timestamp in st.session_state.messages:
    with st.chat_message(role):
        st.markdown(content)

# Chat input
if prompt := st.chat_input("What is your question?"):
    # Add user message to database and session
    save_message(st.session_state.thread_id, "user", prompt)
    st.session_state.messages.append(("user", prompt, datetime.now()))
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate and display assistant response using LangGraph
    with st.chat_message("assistant"):
        # Prepare the input for LangGraph
        messages = [HumanMessage(content=prompt)]
        # Run the graph
        response = graph.invoke({"messages": messages})
        # Extract the response content
        assistant_response = response["messages"][-1].content
        st.markdown(assistant_response)
    
    # Add assistant response to database and session
    save_message(st.session_state.thread_id, "assistant", assistant_response)
    st.session_state.messages.append(("assistant", assistant_response, datetime.now()))