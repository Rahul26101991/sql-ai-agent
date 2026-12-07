import re
import urllib
from langchain_community.utilities import SQLDatabase
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_ollama import ChatOllama


params = urllib.parse.quote_plus(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=AgentDemoDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

db = SQLDatabase.from_uri(f"mssql+pyodbc:///?odbc_connect={params}")

print("Usable Tables:", db.get_usable_table_names())
print("\nSchema:\n", db.get_table_info(["Customers", "Orders"]))


model = ChatOllama(
    model="qwen2.5-coder:1.5b",
    temperature=0,
)

question = "Show all orders placed in November 2026 along with customer names."
schema_text = db.get_table_info(["Customers", "Orders"])

messages = [
    SystemMessage(
        content=(
            "You are a T-SQL expert for SQL Server. "
            "Use ONLY the provided schema. "
            "Output ONLY a single valid T-SQL SELECT query with no markdown fences and no explanation."
        )
    ),
    HumanMessage(content=f"Schema:\n{schema_text}\n\nQuestion: {question}"),
]

raw_sql = model.invoke(messages).content.strip()
clean_sql = re.sub(r"^```(?:sql|tsql)?\s*|\s*```$", "", raw_sql, flags=re.IGNORECASE).strip()

print("\nGenerated T-SQL:\n", clean_sql)


if clean_sql.upper().startswith("SELECT"):
    result = db.run(clean_sql)
    print("\nDatabase Result:\n", result)
else:
    print("\nSkipped execution because query is not a SELECT statement.")