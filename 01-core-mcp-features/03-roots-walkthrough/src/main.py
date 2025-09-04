import asyncio
import os
import sys
from contextlib import AsyncExitStack

from dotenv import load_dotenv

from core.cli import CliApp
from core.cli_chat import CliChat
from core.llm import OpenAILike
from mcp_client import MCPClient


async def main():
    load_dotenv()

    llm = OpenAILike()

    # Get root directories from command line arguments
    root_paths = sys.argv[1:]
    if not root_paths:
        print("Usage: uv run main.py <root1> [root2] ...")
        print("Example: uv run main.py /path/to/videos /another/path")
        sys.exit(1)

    clients = {}
    command, args = ("uv", ["run", "src/mcp_server.py"])

    async with AsyncExitStack() as stack:
        doc_client = await stack.enter_async_context(
            MCPClient(command=command, args=args, roots=root_paths)
        )
        clients["doc_client"] = doc_client

        chat = CliChat(
            doc_client=doc_client,
            clients=clients,
            llm=llm,
        )

        cli = CliApp(chat)
        await cli.initialize()
        await cli.run()


if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    asyncio.run(main())
