from google.adk.agents.llm_agent import Agent
from google.adk.tools.langchain_tool import LangchainTool
from langchain_tavily import TavilySearch

# Create the Tavily search tool
tavily_search = TavilySearch(
    max_results=5,
    topic="general"
)

# Convert the LangChain tool into an ADK-compatible tool
tavily_tool = LangchainTool(tool=tavily_search)

# Create the agent
root_agent = Agent(
    model="gemini-3.5-flash",
    name="root_agent",
    description="A helpful assistant with web search capabilities.",
    instruction=(
        "Answer user questions accurately. "
        "Use the Tavily search tool when you need current information "
        "or need to verify facts. "
        "Provide sources when using search results."
    ),
    tools=[tavily_tool]
)