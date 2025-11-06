import asyncio
from dotenv import load_dotenv
import os

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_openai import ChatOpenAI
#from langgraph.prebuilt import create_react_agent
from langchain.agents import create_agent

load_dotenv()
#print(os.getenv("OPENAI_API_KEY"))

llm = ChatOpenAI()


stdio_server_params = StdioServerParameters(
    command="python",
    args=["C:\Users\goekhan.karacay\Desktop\projects\mcp-servers\langchain_mcp\sifirdan\servers\math_server.py"],
)

async def main():
    print("Hello from sifirdan!")


if __name__ == "__main__":
    asyncio.run(main())
