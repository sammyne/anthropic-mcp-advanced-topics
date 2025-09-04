import asyncio

# from anthropic import AsyncAnthropic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.session import RequestContext
from mcp.types import (
    CreateMessageRequestParams,
    CreateMessageResult,
    TextContent,
    SamplingMessage,
)

from llm import OpenAILike

# anthropic_client = AsyncAnthropic()
# model = "claude-sonnet-4-0"
llm = OpenAILike()

server_params = StdioServerParameters(
    command="uv",
    args=["run", "src/server.py"],
)


async def chat(input_messages: list[SamplingMessage], max_tokens=4000):
    messages = []
    for msg in input_messages:
        if msg.role == "user" and msg.content.type == "text":
            content = (
                msg.content.text if hasattr(msg.content, "text") else str(msg.content)
            )
            messages.append({"role": "user", "content": content})
        elif msg.role == "assistant" and msg.content.type == "text":
            content = (
                msg.content.text if hasattr(msg.content, "text") else str(msg.content)
            )
            messages.append({"role": "assistant", "content": content})

    # response = await anthropic_client.messages.create(
    #     model=model,
    #     messages=messages,
    #     max_tokens=max_tokens,
    # )
    response = llm.client.chat.completions.create(messages=messages, model=llm.model, max_tokens=max_tokens)

    text = "".join([p.message.content for p in response.choices if p.message.content])
    return text


async def sampling_callback(
    context: RequestContext, params: CreateMessageRequestParams
):
    text = await chat(params.messages)

    return CreateMessageResult(
        role="assistant",
        model=llm.model,
        content=TextContent(type="text", text=text),
    )


async def run():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(
            read, write, sampling_callback=sampling_callback
        ) as session:
            await session.initialize()

            # 带归纳的内容
            text = "On the client, you must implement a sampling callback. It will receive a list of messages provided by the server."

            result = await session.call_tool(
                name="summarize",
                arguments={"text_to_summarize": text},
            )
            print(result.content)


if __name__ == "__main__":
    import asyncio

    asyncio.run(run())
