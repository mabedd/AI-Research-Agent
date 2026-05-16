from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

from tools import (
    search_tool,
    wiki_tool,
    save_tool,
)

load_dotenv()


class ResearchTable(BaseModel):
    title: str
    headers: list[str]
    rows: list[list[str]]


class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]
    tables: list[ResearchTable] = []


llm = ChatOpenAI(model="gpt-4o-mini")

tools = [
    search_tool,
    wiki_tool,
    save_tool,
]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are an AI research assistant.

    Always:
    - Use tools when needed
    - Return concise research summaries
    - Include tables whenever relevant
    - Use structured responses
    """,
    response_format=ResearchResponse,
)

print("Welcome to the AI Research Assistant!")

query = input("Enter your research query: ")

response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": query
            }
        ]
    }
)

structured = response["structured_response"]

print("\n=== Research Result ===")

print(f"Topic: {structured.topic}")
print(f"\nSummary:\n{structured.summary}")

print("\nSources:")
for source in structured.sources:
    print(f"- {source}")

print("\nTools Used:")
for tool in structured.tools_used:
    print(f"- {tool}")

# Optional auto-save example
save_tool.invoke(
    {
        "topic": structured.topic,
        "summary": structured.summary,
        "sources": structured.sources,
        "tables": [
            table.model_dump()
            for table in structured.tables
        ],
        "filename": "research_output.docx",
    }
)

print("\nResearch saved to research_output.docx")