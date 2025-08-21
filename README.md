# LangGraph Chatbot with Streamlit

This is a chatbot application built with LangGraph and Streamlit, featuring SQLite database integration for persistent chat history management and powered by Groq's LLMs.

## Features

- Chat with an AI assistant powered by LangGraph and Groq LLMs
- Persistent chat history stored in SQLite database
- Thread-based conversation management
- Create new chat sessions
- Delete existing chat sessions
- Continue previous conversations
- Configurable through environment variables

## Prerequisites

Make sure you have Python 3.8+ installed on your system.

## Installation

1. Clone or download this repository
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Configuration

1. Copy the `.env.example` file to `.env`:
   ```
   cp .env.example .env
   ```

2. Get your Groq API key from [Groq Cloud](https://console.groq.com/)

3. Add your API key to the `.env` file:
   ```
   GROQ_API_KEY=your_actual_api_key_here
   ```

## Usage

1. Run the Streamlit application:
   ```
   streamlit run app.py
   ```

2. The application will open in your default web browser

## Database Initialization

Optionally, you can initialize the database schema manually:
```
python init_db.py
```

## How to Use

1. Type your message in the chat input at the bottom
2. Press Enter or click the send button to submit
3. The AI assistant will respond to your message
4. Use the sidebar to:
   - Create a new chat session with the "New Chat" button
   - Switch between existing chat sessions
   - Delete chat sessions using the trash icon

## Project Structure

- `app.py`: Main Streamlit application
- `graph.py`: LangGraph implementation with Groq integration
- `config.py`: Configuration management
- `init_db.py`: Database initialization script
- `chatbot.db`: SQLite database (created automatically on first run)
- `requirements.txt`: Python package dependencies
- `.env.example`: Example environment variables configuration

## Supported Models

The application currently uses the `llama3-8b-8192` model by default. You can change this by modifying the `LLM_MODEL` variable in your `.env` file. Groq supports several models including:

- `llama3-8b-8192` (default)
- `llama3-70b-8192`
- `mixtral-8x7b-32768`
- `gemma-7b-it`

## Customization

To customize the AI assistant behavior, modify the `chatbot` function in `graph.py`. You can adjust parameters like temperature or switch to a different model by modifying the environment variables.