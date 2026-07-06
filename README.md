# Text-to-SQL Agent using LangGraph and MySQL

A Text-to-SQL agent built with LangGraph, OpenAI GPT-4o-mini, MySQL, and Streamlit that converts natural language questions into SQL queries and provides answers in plain English.

## Features

- Natural language to SQL conversion
- Multi-database support (MySQL, PostgreSQL, SQLite)
- Query explanation mode
- SQL query visualization
- Result table visualization
- Chat-based interface
- Database schema inspection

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

## Workflow

1. User enters a question in plain English.
2. The agent retrieves database schema information.
3. The LLM generates an SQL query.
4. The query is validated for safety.
5. The query is executed against the selected database.
6. Results are returned to the LLM.
7. The LLM generates a natural language answer.
8. The UI displays:
   - Final Answer
   - SQL Query
   - Query Explanation
   - Result Table

## Supported Databases

- MySQL
- PostgreSQL
- SQLite

