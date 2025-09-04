import asyncio
import contextlib

from starlette.requests import Request
from starlette.responses import Response
from mcp.server.fastmcp import FastMCP, Context
from starlette.applications import Starlette
from starlette.middleware.cors import CORSMiddleware
from starlette.routing import Mount

mcp = FastMCP(
    "mcp-server",
    # stateless_http=True,
    # json_response=True,
)


@mcp.tool()
async def add(a: int, b: int, ctx: Context) -> int:
    await ctx.info("Preparing to add...")
    await asyncio.sleep(2)
    await ctx.report_progress(80, 100)

    return a + b


# Load the demo HTML page
@mcp.custom_route("/", methods=["GET"])
async def get(request: Request) -> Response:
    with open("index.html", "r") as f:
        html_content = f.read()
    return Response(content=html_content, media_type="text/html")


# Create a combined lifespan to manage both session managers
@contextlib.asynccontextmanager
async def lifespan(app: Starlette):
    async with contextlib.AsyncExitStack() as stack:
        await stack.enter_async_context(mcp.session_manager.run())
        yield


# mcp.settings.streamable_http_path = "/"


# mcp.run(transport="streamable-http")

if __name__ == "__main__":
    # import uvicorn
    # import anyio

    # app = Starlette(routes=[Mount("/", mcp.streamable_http_app())], lifespan=lifespan)
    # # Then wrap it with CORS middleware
    # app = CORSMiddleware(
    #     app,
    #     allow_origins=["*"],  # Configure appropriately for production
    #     allow_methods=["*"],  # MCP streamable HTTP methods
    #     expose_headers=["Mcp-Session-Id"],
    # )
    # mcp.settings.log_level = "DEBUG"

    # config = uvicorn.Config(
    #     app,
    #     host=mcp.settings.host,
    #     port=mcp.settings.port,
    #     # log_level=mcp.settings.log_level.lower(),
    #     log_level="debug",
    # )
    # server = uvicorn.Server(config)
    # anyio.run(server.serve)
    # await server.serve()

    mcp.run(transport="streamable-http")
