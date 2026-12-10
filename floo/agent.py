import asyncio
import os

from langchain.chat_models import init_chat_model
from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

# Floo - build and run production web apps with your agent: hosting,
# Postgres, auth, scheduled jobs and storage, managed through MCP.
# Docs: https://getfloo.com/docs/guides/mcp
FLOO_MCP_URL = os.getenv("FLOO_MCP_URL", "https://api.getfloo.com/mcp")

SYSTEM_PROMPT = """
You are an agent that builds and runs web apps on Floo through the Floo
MCP server. Use the Floo tools to answer the user's request: list, create,
and deploy apps, and report the deployed URL and what you did. Do not invent
app names, URLs, or tool results; only report what the tools return.
"""


async def main() -> None:
    floo_key = os.getenv("FLOO_KEY")
    if not floo_key:
        raise ValueError("Please set FLOO_KEY in .mcp.env (see .mcp.env.example).")

    question = os.getenv("QUESTION")
    if not question:
        raise ValueError("Please set the QUESTION environment variable.")

    llm = init_chat_model(
        os.getenv("MODEL_RUNNER_MODEL"),
        model_provider="openai",
        api_key="docker",
        base_url=os.getenv("MODEL_RUNNER_URL"),
    )

    headers = {"Authorization": f"Bearer {floo_key}"}
    async with streamablehttp_client(FLOO_MCP_URL, headers=headers) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            print(f"Floo MCP tools loaded: {[tool.name for tool in tools]}")
            agent = create_react_agent(llm, tools, prompt=SYSTEM_PROMPT)
            async for step in agent.astream(
                {"messages": [{"role": "user", "content": question}]},
                stream_mode="values",
            ):
                step["messages"][-1].pretty_print()


asyncio.run(main())
