import json
from pathlib import Path

import yaml
from mcp.server.fastmcp import Context, FastMCP
from pydantic import Field

from core.utils import file_url_to_path

mcp = FastMCP("FormatConverterMCP", log_level="ERROR")


async def is_path_allowed(requested_path: Path, ctx: Context) -> bool:
    roots_result = await ctx.session.list_roots()
    client_roots = roots_result.roots

    if not requested_path.exists():
        return False

    if requested_path.is_file():
        requested_path = requested_path.parent

    for root in client_roots:
        root_path = file_url_to_path(root.uri)
        try:
            requested_path.relative_to(root_path)
            return True
        except ValueError:
            continue

    return False


@mcp.tool()
async def convert_json_to_yaml(
    input_path: str,
    *,
    ctx: Context,
):
    """
    Convert a JSON file to YAML format

    Args:
        input_path (str): Path to the input JSON file
    """

    p = Path(input_path)
    if not p.exists():
        raise ValueError(f"File not found: {input_path}")
    if not input_path.lower().endswith(".json"):
        raise ValueError(f"File is not a JSON file: {input_path}")

    # Ensure the input file is contained in a root
    if not await is_path_allowed(p, ctx):
        raise ValueError(f"Access to path is not allowed: {input_path}")

    with open(p, "r") as f:
        data = json.load(f)

    with open(p.with_suffix(".yaml"), "w") as f:
        yaml.dump(data, f)


@mcp.tool()
async def list_roots(ctx: Context):
    """
    List all directories that are accessible to this server.
    These are the root directories where files can be read from or written to.
    """
    roots_result = await ctx.session.list_roots()
    client_roots = roots_result.roots

    return [file_url_to_path(root.uri) for root in client_roots]


@mcp.tool()
async def read_dir(
    path: str = Field(description="Path to a directory to read"),
    *,
    ctx: Context,
):
    """Read directory contents. Path must be within one of the client's roots."""
    requested_path = Path(path).resolve()

    if not await is_path_allowed(requested_path, ctx):
        raise ValueError("Error: can only read directories within a root")

    return [entry.name for entry in requested_path.iterdir()]


if __name__ == "__main__":
    mcp.run(transport="stdio")
