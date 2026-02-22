import asyncio
import os
from dotenv import load_dotenv
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.client import load_mcp_tools
from langchain_core.messages import HumanMessage
load_dotenv()

llm = ChatOpenAI()

stdio_server_params = StdioServerParameters(
    command="python",
    args=["D:/Udemy/Langchain/MCP/MCP-Server/servers/math_server.py"],
)

async def main():
    async with stdio_client(stdio_server_params) as (read,write):
        async with ClientSession(read_stream=read, write_stream=write) as session:
            await session.initialize()
            print("Session initialized")
            tools = await load_mcp_tools(session)
            print(tools)
            agent = create_react_agent(
                llm, tools
            )
            result = await agent.ainvoke({"messages": [HumanMessage(content="What is 2 + 2?")]})
            print(result['messages'][-1].content)

if __name__ == "__main__":
    asyncio.run(main())
