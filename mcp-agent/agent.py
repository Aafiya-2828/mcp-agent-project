import asyncio
import json
import pathlib
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = pathlib.Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))  # so Python can find the common folder
from common.llm import chat

SYSTEM = "You answer questions using the tools. If the tools don't have the answer, say so."


async def ask(question):
    """Returns (answer, list of tools used)."""
    server = StdioServerParameters(command=sys.executable, args=[str(HERE / "server.py")])
    used = []
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # Describe the MCP tools in the format the model understands
            listed = await session.list_tools()
            tools = [{"type": "function",
                      "function": {"name": t.name,
                                   "description": t.description,
                                   "parameters": t.input_schema}}
                     for t in listed.tools]

            messages = [{"role": "system", "content": SYSTEM},
                        {"role": "user", "content": question}]

            for _ in range(5):  # safety limit so it can't loop forever
                msg = chat(messages, tools)
                if not msg.tool_calls:
                    return msg.content, used

                messages.append(msg.model_dump(exclude_none=True))
                for call in msg.tool_calls:
                    name = call.function.name
                    args = json.loads(call.function.arguments)
                    print(f"  [tool] {name} {args}")
                    used.append(name)
                    result = await session.call_tool(name, args)
                    text = "\n".join(c.text for c in result.content if c.type == "text")
                    messages.append({"role": "tool",
                                     "tool_call_id": call.id,
                                     "content": text})
    return "Stopped after 5 steps.", used


if __name__ == "__main__":
    answer, _ = asyncio.run(ask(sys.argv[1]))
    print(answer)