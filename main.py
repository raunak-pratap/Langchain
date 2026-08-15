from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file  

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

tavily = TavilyClient()

@tool
def search(query: str) -> str:
    """Search for information using Tavily."""
    return tavily.search(query)


llm = ChatOpenAI()
tools = [search]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Starting the agent...")
    result = agent.invoke({
    "messages": [
        HumanMessage(content="Search for the latest news on AI")
    ]
        })
    print(f"Agent result: {result}")




if __name__ == "__main__":
    main()