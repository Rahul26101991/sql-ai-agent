# Local Text-to-SQL on SQL Server 2025 with Ollama and LangChain

A local, zero-cost workflow on Windows that creates a sample database on **SQL Server 2025**, extracts live table schemas and sample rows via LangChain's `SQLDatabase`, generates T-SQL queries with a local **Ollama** model (`qwen2.5-coder:1.5b`), and executes read-only `SELECT` queries against the local database.

> **Note:** This setup uses direct schema and sample-row injection into the prompt rather than RAG (no embeddings or vector store).

## Tech Stack

- **OS & Environment:** Windows, Python virtual environment (`.venv`)
- **Database:** SQL Server 2025 (default instance on `localhost`, Windows Authentication)
- **Connectivity:** Microsoft ODBC Driver 18 for SQL Server, `pyodbc`, SQLAlchemy, LangChain `SQLDatabase`
- **Local LLM:** Ollama running `qwen2.5-coder:1.5b` (`temperature=0`) via `langchain-ollama`

## Project Structure

```text
sql-ai-agent/
├── .gitignore
├── README.md
├── setup_db.py    # Creates AgentDemoDB, Customers, and Orders tables + sample data
└── sql_test.py    # Reads schema, generates T-SQL via Ollama, and runs SELECT queries



Setup & Execution
1. Provision the Demo Database
Run setup_db.py to create AgentDemoDB (if not already present), create dbo.Customers and dbo.Orders, and insert sample rows idempotently:

PowerShell
py .\setup_db.py
2. Run Schema-Grounded Query Generation & Execution
Run sql_test.py to inspect usable tables and schema details, generate a T-SQL SELECT query from the question, strip markdown code fences if present, and run the query when it starts with SELECT:

PowerShell
py .\sql_test.py