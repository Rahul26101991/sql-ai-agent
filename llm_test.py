from langchain_core.messages import HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

model = ChatOllama(
    model = "qwen2.5-coder:1.5b",
    temperature = 0,
)

message = [
    SystemMessage(content="You are a T-SQL assistant. Output only a single valid SQL Server query."),
    HumanMessage(content="Get the top 5 orders by total amount from dbo.Orders."),
]


response = model.invoke(message)
print(response.content)