# Text-to-SQL Agent using LangGraph and MySQL

A Text-to-SQL agent built with LangGraph, OpenAI GPT-4o-mini, MySQL, and Streamlit that converts natural language questions into SQL queries and provides answers in plain English.

## Features

- Natural language to SQL conversion
- LangGraph workflow orchestration
- Automatic schema discovery
- SQL query validation and safety checks
- Read-only database access
- Natural language answer generation
- Streamlit-based chat interface
- Interactive SQL query visualization
- Database schema explorer
- Chat history management

## Tech Stack

- Python
- OpenAI GPT-4o-mini
- LangGraph
- LangChain
- MySQL
- SQLAlchemy
- Streamlit
- python-dotenv

## How It Works
The agent first retrieves the database schema and sends it to the LLM along with the user's question. The model generates a SQL query, which is validated to prevent destructive operations such as DELETE, UPDATE, INSERT, DROP, and ALTER statements. The query is then executed against the MySQL database, and the results are converted into a clear natural language response for the user.
